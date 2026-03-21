package com.smartstock.backend.model;

import org.springframework.data.annotation.Id;
import org.springframework.data.mongodb.core.mapping.Document;

import java.time.LocalDate;
import java.time.LocalDateTime;

@Document(collection = "forecasts")
public class Forecast {

    @Id
    private String id;
    private String productName;
    private LocalDate forecastDate;
    private Double predictedQuantity;
    private LocalDateTime createdAt;

    public Forecast() {
    }

    public Forecast(String productName, LocalDate forecastDate, Double predictedQuantity, LocalDateTime createdAt) {
        this.productName = productName;
        this.forecastDate = forecastDate;
        this.predictedQuantity = predictedQuantity;
        this.createdAt = createdAt;
    }

    public String getId() {
        return id;
    }

    public void setId(String id) {
        this.id = id;
    }

    public String getProductName() {
        return productName;
    }

    public void setProductName(String productName) {
        this.productName = productName;
    }

    public LocalDate getForecastDate() {
        return forecastDate;
    }

    public void setForecastDate(LocalDate forecastDate) {
        this.forecastDate = forecastDate;
    }

    public Double getPredictedQuantity() {
        return predictedQuantity;
    }

    public void setPredictedQuantity(Double predictedQuantity) {
        this.predictedQuantity = predictedQuantity;
    }

    public LocalDateTime getCreatedAt() {
        return createdAt;
    }

    public void setCreatedAt(LocalDateTime createdAt) {
        this.createdAt = createdAt;
    }
}
