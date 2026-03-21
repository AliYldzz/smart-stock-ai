package com.smartstock.backend.repository;

import com.smartstock.backend.model.Product;
import org.springframework.data.mongodb.repository.MongoRepository;
import org.springframework.data.mongodb.repository.Query;
import org.springframework.stereotype.Repository;

import java.util.List;

@Repository
public interface ProductRepository extends MongoRepository<Product, String> {

    // Stok seviyesi minThreshold'un altında olanları getirir
    @Query("{ $expr: { $lt: ['$currentStock', '$minThreshold'] } }")
    List<Product> findProductsWithCriticalStock();
}
