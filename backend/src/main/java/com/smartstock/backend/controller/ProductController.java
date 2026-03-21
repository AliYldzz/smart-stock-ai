package com.smartstock.backend.controller;

import com.smartstock.backend.model.Product;
import com.smartstock.backend.repository.ProductRepository;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.web.bind.annotation.GetMapping;
import org.springframework.web.bind.annotation.RequestMapping;
import org.springframework.web.bind.annotation.RestController;

import java.util.List;

@RestController
@RequestMapping("/api/products")
public class ProductController {

    private final ProductRepository productRepository;

    @Autowired
    public ProductController(ProductRepository productRepository) {
        this.productRepository = productRepository;
    }

    // Tüm ürünleri listeleyen ana endpoint
    @GetMapping
    public List<Product> getAllProducts() {
        return productRepository.findAll();
    }

    // Kritik Stok olan ürünleri listeleyen endpoint
    @GetMapping("/critical-stock")
    public List<Product> getCriticalStockProducts() {
        return productRepository.findProductsWithCriticalStock();
    }
}
