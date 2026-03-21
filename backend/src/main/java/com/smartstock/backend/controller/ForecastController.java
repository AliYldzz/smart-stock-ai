package com.smartstock.backend.controller;

import com.smartstock.backend.model.Forecast;
import com.smartstock.backend.service.AIIntegrationService;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.web.bind.annotation.GetMapping;
import org.springframework.web.bind.annotation.RequestMapping;
import org.springframework.web.bind.annotation.RestController;
import org.springframework.web.bind.annotation.CrossOrigin;
import org.springframework.web.bind.annotation.RequestMethod;
import com.smartstock.backend.repository.ForecastRepository;

import java.util.List;

@RestController
@RequestMapping("/api/forecast")
@CrossOrigin(origins = {"http://localhost:5173", "http://localhost:5174"}, allowedHeaders = "*", methods = {RequestMethod.GET, RequestMethod.POST})
public class ForecastController {

    private final AIIntegrationService aiIntegrationService;
    private final ForecastRepository forecastRepository;

    @Autowired
    public ForecastController(AIIntegrationService aiIntegrationService, ForecastRepository forecastRepository) {
        this.aiIntegrationService = aiIntegrationService;
        this.forecastRepository = forecastRepository;
    }

    // Ana Endpoint: Veritabanındaki hazır verileri döndürür (AI Çalıştırmaz)
    @GetMapping
    public List<Forecast> getAllForecasts() {
        try {
            return forecastRepository.findAll();
        } catch (Exception e) {
            System.err.println("Veritabanından tahminler okunamadı: " + e.getMessage());
            e.printStackTrace();
            throw e;
        }
    }

    // AI Trigger Endpoint: Python scriptini çalıştırır ve üretilen yeni verileri döndürür
    @GetMapping("/run")
    public List<Forecast> runForecast(@org.springframework.web.bind.annotation.RequestParam(required = false) String productId) {
        try {
            return aiIntegrationService.runSalesPrediction(productId);
        } catch (Exception e) {
            System.err.println("Python AI betiği tetiklenirken ciddi bir HATA oluştu: " + e.getMessage());
            e.printStackTrace();
            throw e;
        }
    }
}
