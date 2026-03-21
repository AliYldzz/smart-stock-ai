package com.smartstock.backend.exception;

import org.slf4j.Logger;
import org.slf4j.LoggerFactory;
import org.springframework.http.HttpStatus;
import org.springframework.http.ResponseEntity;
import org.springframework.web.bind.annotation.ControllerAdvice;
import org.springframework.web.bind.annotation.ExceptionHandler;

import java.util.HashMap;
import java.util.Map;

@ControllerAdvice
public class GlobalExceptionHandler {

    private static final Logger logger = LoggerFactory.getLogger(GlobalExceptionHandler.class);

    @ExceptionHandler(Exception.class)
    public ResponseEntity<Map<String, String>> handleAllExceptions(Exception ex) {
        // Hata detayları sadece sistem loglarına yazılır (Stack Trace)
        logger.error("Sistemde beklenmeyen bir hata olustu: ", ex);

        // Kullanıcıya teknik detay içermeyen, temiz ve jenerik bir mesaj gönderilir
        Map<String, String> errorResponse = new HashMap<>();
        errorResponse.put("error", "Bir hata oluştu, lütfen daha sonra tekrar deneyin.");
        
        return new ResponseEntity<>(errorResponse, HttpStatus.INTERNAL_SERVER_ERROR);
    }
}
