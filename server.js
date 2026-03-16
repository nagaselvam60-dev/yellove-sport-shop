const express = require('express');
const cors = require('cors');
const bodyParser = require('body-parser');
const path = require('path');
const db = require('./database');

const app = express();
const PORT = process.env.PORT || 3000;

app.use(cors());
app.use(bodyParser.json());
app.use(bodyParser.urlencoded({ extended: true }));

// Serve static files from the root directory
app.use(express.static(__dirname));

// API Endpoint: Get all products
app.get('/api/products', (req, res) => {
    db.all("SELECT * FROM products", [], (err, rows) => {
        if (err) {
            res.status(500).json({ error: err.message });
            return;
        }
        res.json({
            message: "success",
            data: rows
        });
    });
});

// API Endpoint: Submit an order (records to DB before optionally directing user to WhatsApp frontend)
app.post('/api/orders', (req, res) => {
    const { customer_name, customer_phone, product_name, price } = req.body;
    
    if (!product_name || !price) {
        res.status(400).json({ error: "Product name and price are required" });
        return;
    }

    db.run(
        `INSERT INTO orders (customer_name, customer_phone, product_name, price) VALUES (?, ?, ?, ?)`,
        [customer_name || 'Guest', customer_phone || 'None', product_name, price],
        function(err) {
            if (err) {
                res.status(500).json({ error: err.message });
                return;
            }
            res.json({
                message: "Order placed successfully",
                orderId: this.lastID
            });
        }
    );
});

// API Endpoint: Submit contact message
app.post('/api/contacts', (req, res) => {
    const { name, email, subject, message } = req.body;
    db.run(
        `INSERT INTO contacts (name, email, subject, message) VALUES (?, ?, ?, ?)`,
        [name, email, subject, message],
        function(err) {
            if (err) {
                res.status(500).json({ error: err.message });
                return;
            }
            res.json({
                message: "Message sent successfully",
                contactId: this.lastID
            });
        }
    );
});

// Fallback route: let express serve index.html for unknown routes if it's SPA, but ours is multi-page.
// Simply logging the server start.
app.listen(PORT, () => {
    console.log(`Server is running on http://localhost:${PORT}`);
});
