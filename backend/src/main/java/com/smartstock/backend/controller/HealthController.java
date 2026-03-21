package com.smartstock.backend.controller;

import org.springframework.web.bind.annotation.GetMapping;
import org.springframework.web.bind.annotation.RestController;

@RestController
public class HealthController {

    // Render veya başka bir sunucu "/" (kök) dizinine istek atıp ayakta mıyız diye kontrol ettiğinde (Health Check)
    // 404 NoResourceFoundException hatası dönmemesi için basit bir OK mesajı döndürüyoruz.
    @GetMapping("/")
    public String healthCheck() {
        return "{\"status\": \"UP\", \"service\": \"SmartStock AI Backend\", \"message\": \"Backend is alive and running flawlessly!\"}";
    }
}
