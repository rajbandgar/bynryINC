-- CREATE TABLE Company (
--   id SERIAL PRIMARY KEY,
--   name VARCHAR(100) NOT NULL
-- );

-- CREATE TABLE Warehouse (
--   id SERIAL PRIMARY KEY,
--   name VARCHAR(100) NOT NULL,
--   company_id INT REFERENCES Company(id)
-- );

-- CREATE TABLE Product (
--   id SERIAL PRIMARY KEY,
--   name VARCHAR(100) NOT NULL,
--   sku VARCHAR(50) UNIQUE NOT NULL,
--   price DECIMAL(10,2) NOT NULL
-- );

-- CREATE TABLE Supplier (
--   id SERIAL PRIMARY KEY,
--   name VARCHAR(100) NOT NULL,
--   contact_email VARCHAR(100)
-- );

-- CREATE TABLE Inventory (
--   id SERIAL PRIMARY KEY,
--   product_id INT REFERENCES Product(id),
--   warehouse_id INT REFERENCES Warehouse(id),
--   quantity INT DEFAULT 0,
--   UNIQUE(product_id, warehouse_id)
-- );

-- CREATE TABLE Order (
--   id SERIAL PRIMARY KEY,
--   company_id INT REFERENCES Company(id),
--   created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
-- );

-- CREATE TABLE OrderItem (
--   id SERIAL PRIMARY KEY,
--   order_id INT REFERENCES Order(id),
--   product_id INT REFERENCES Product(id),
--   quantity INT
-- );

-- CREATE TABLE InventoryChange (
--   id SERIAL PRIMARY KEY,
  product_id INT REFERENCES Product(id),
--   warehouse_id INT REFERENCES Warehouse(id),
--   change INT,
--   reason TEXT,
--   created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
-- );

-- -- # Questions for Product Team
-- -- 1.Are products global or company-specific?
-- -- 2.Should thresholds be per-product or per-warehouse?
-- -- 3.Do bundles reduce child inventory automatically?
-- -- 4.Multi-currency required?
-- -- 5.How to handle reservations vs physical stock?