package com.smartstock.backend.service;

import com.smartstock.backend.model.Forecast;
import com.smartstock.backend.repository.ForecastRepository;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.beans.factory.annotation.Value;
import org.springframework.stereotype.Service;

import java.io.BufferedReader;
import java.io.File;
import java.io.InputStreamReader;
import java.time.LocalDate;
import java.time.LocalDateTime;
import java.util.ArrayList;
import java.util.List;
import java.util.regex.Matcher;
import java.util.regex.Pattern;

@Service
public class AIIntegrationService {

    @Value("${ai.python.cmd:}")
    private String pythonCmd;

    private final ForecastRepository forecastRepository;
    private final com.smartstock.backend.repository.ProductRepository productRepository;

    @Autowired
    public AIIntegrationService(ForecastRepository forecastRepository, com.smartstock.backend.repository.ProductRepository productRepository) {
        this.forecastRepository = forecastRepository;
        this.productRepository = productRepository;
    }

    public List<Forecast> runSalesPrediction(String productId) {
        List<Forecast> newForecasts = new ArrayList<>();
        
        // Veritabanından spesifik ürün adını bul (Yoksa varsayılan 'Taze Ekmek' yap)
        String sampleProductName = "Taze Ekmek";
        try {
            if (productId != null && !productId.trim().isEmpty()) {
                var productOpt = productRepository.findById(productId);
                if (productOpt.isPresent()) {
                    sampleProductName = productOpt.get().getName();
                }
            } else {
                var products = productRepository.findAll();
                if (products != null && !products.isEmpty()) {
                    sampleProductName = products.get(0).getName();
                }
            }
        } catch (Exception e) {
            System.err.println("Kayıtlı ürün bulunamadı, varsayılan isim eklenecek: " + e.getMessage());
        }
        
        try {
            // Dinamik Çalışma Dizini (GitHub Uyumluluğu)
            String userDir = System.getProperty("user.dir");
            File currentDir = new File(userDir);
            
            // Eğer Java "backend" klasöründen tetikleniyorsa bir üst klasöre (SmartStockAI) çık
            File baseDir = currentDir.getName().equals("backend") ? currentDir.getParentFile() : currentDir;
            
            // İşletim sistemine (Mac, Linux, Windows) ve kullanıcı ayarlarına göre Dinamik Python Uzantısı (Path)
            String pythonPath;
            if (pythonCmd != null && !pythonCmd.trim().isEmpty()) {
                // Eğer kullanıcı .env içerisinden kendi Python yolunu dayattıysa direkt onu al
                pythonPath = pythonCmd;
            } else {
                // Tanımlanmadıysa sistemin mimarisini oku ve akıllıca karar ver
                String osName = System.getProperty("os.name").toLowerCase();
                if (osName.contains("win")) {
                    pythonPath = new File(baseDir, "ai_service/venv/Scripts/python.exe").getAbsolutePath();
                } else {
                    // Mac ve Linux ortamlarında Scripts değil, bin klasörü üzerinden okunur
                    pythonPath = new File(baseDir, "ai_service/venv/bin/python").getAbsolutePath();
                }
            }
            
            String scriptPath = new File(baseDir, "ai_service/predict_sales.py".replace("/", File.separator)).getAbsolutePath();

            String todayStr = java.time.LocalDate.now().toString();

            // Eğer spesifik bir ürün seçildiyse Python'a argüman olarak ver, ardından LocalDate'i pasla.
            ProcessBuilder processBuilder;
            if (productId != null && !productId.trim().isEmpty()) {
                processBuilder = new ProcessBuilder(pythonPath, scriptPath, productId, todayStr);
            } else {
                processBuilder = new ProcessBuilder(pythonPath, scriptPath, "ALL", todayStr);
            }
            processBuilder.directory(baseDir);
            
            // Redirect error stream so we can see issues if python fails
            processBuilder.redirectErrorStream(true);

            Process process = processBuilder.start();

            // Output Parser - StandardCharsets.UTF_8 kullanımı ile Türkçe karakter bozulmalarını azaltma
            BufferedReader reader = new BufferedReader(new InputStreamReader(process.getInputStream(), java.nio.charset.StandardCharsets.UTF_8));
            String line;
            
            // Çok esnek Regex: Sadece baştaki Tarihi [YYYY-MM-DD] ve ~ işaretinden sonraki rakamı yakalar. 
            // Aradaki Türkçe kelimelerin bozuk (garbled) gelme ihtimaline karşı kelimelere hiç bakmaz.
            Pattern pattern = Pattern.compile("\\[(\\d{4}-\\d{2}-\\d{2})\\].*?~\\s*(\\d+)");

            while ((line = reader.readLine()) != null) {
                System.out.println("PYTHON OUTPUT: " + line); // Çıktıyı Java konsolunda izleyelim
                
                // Satırda tarih formatı [YYYY-MM-DD] ve ~ sembolü geçmiyorsa (örneğin log veya bilgi mesajıysa) direkt es geç
                if (!line.matches(".*\\[\\d{4}-\\d{2}-\\d{2}\\].*~.*")) {
                    continue;
                }
                
                try {
                    Matcher matcher = pattern.matcher(line);
                    if (matcher.find()) {
                        String dateStr = matcher.group(1);
                        Double quantity = Double.parseDouble(matcher.group(2));
                        
                        Forecast forecast = new Forecast();
                        forecast.setProductName(sampleProductName);
                        forecast.setForecastDate(LocalDate.parse(dateStr));
                        forecast.setPredictedQuantity(quantity);
                        forecast.setCreatedAt(LocalDateTime.now());
                        
                        newForecasts.add(forecast);
                    }
                } catch (Exception e) {
                    System.err.println("SATIR PARSE EDİLEMEDİ (" + line + "): " + e.getMessage());
                }
            }
            
            process.waitFor(); // Wait for python process to complete completely.
            
            // Tahminleri MongoDB'ye tek satırda kaydet
            if (!newForecasts.isEmpty()) {
                // İsteğe bağlı, her tahminden önce eski verileri silmek isterseniz:
                // forecastRepository.deleteAll(); 
                forecastRepository.saveAll(newForecasts);
            }

        } catch (Exception e) {
            e.printStackTrace();
        }

        return newForecasts;
    }
}
