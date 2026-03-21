package com.smartstock.backend.model;

import org.springframework.data.annotation.Id;
import org.springframework.data.mongodb.core.mapping.Document;

import java.math.BigDecimal;

@Document(collection = "products")
public class Product {

    @Id
    private String id;

    private String name;
    private String category;

    // Stok bilgileri
    private Integer currentStock;
    private Integer minThreshold;

    // Fiyat ve satış hızı
    private BigDecimal price;
    private Double dailySalesAverage;

    public Product() {
    }

    public Product(String name, String category, Integer currentStock, Integer minThreshold, BigDecimal price,
            Double dailySalesAverage) {
        this.name = name;
        this.category = category;
        this.currentStock = currentStock;
        this.minThreshold = minThreshold;
        this.price = price;
        this.dailySalesAverage = dailySalesAverage;
    }

    public String getId() {
        return id;
    }

    public void setId(String id) {
        this.id = id;
    }

    public String getName() {
        return name;
    }

    public void setName(String name) {
        this.name = name;
    }

    public String getCategory() {
        return category;
    }

    public void setCategory(String category) {
        this.category = category;
    }

    public Integer getCurrentStock() {
        return currentStock;
    }

    public void setCurrentStock(Integer currentStock) {
        this.currentStock = currentStock;
    }

    public Integer getMinThreshold() {
        return minThreshold;
    }

    public void setMinThreshold(Integer minThreshold) {
        this.minThreshold = minThreshold;
    }

    public BigDecimal getPrice() {
        return price;
    }

    public void setPrice(BigDecimal price) {
        this.price = price;
    }

    public Double getDailySalesAverage() {
        return dailySalesAverage;
    }

    public void setDailySalesAverage(Double dailySalesAverage) {
        this.dailySalesAverage = dailySalesAverage;
    }

    public Integer getEstimatedDays() {
        if (currentStock == null || dailySalesAverage == null || dailySalesAverage <= 0) {
            return null;
        }
        return (int) Math.round(currentStock / dailySalesAverage);
    }
}
