-- URL Attribution Analytics Database Schema

-- Campaigns table
CREATE TABLE campaigns (
    id SERIAL PRIMARY KEY,
    name VARCHAR(255) NOT NULL,
    created_at TIMESTAMP DEFAULT NOW(),
    updated_at TIMESTAMP DEFAULT NOW()
);

-- Links table (short URLs)
CREATE TABLE links (
    id SERIAL PRIMARY KEY,
    slug VARCHAR(50) UNIQUE NOT NULL,
    destination_url TEXT NOT NULL,
    campaign_id INTEGER REFERENCES campaigns(id),
    utm_source VARCHAR(255),
    utm_medium VARCHAR(255),
    utm_campaign VARCHAR(255),
    utm_content VARCHAR(255),
    created_at TIMESTAMP DEFAULT NOW(),
    clicks_count INTEGER DEFAULT 0
);

-- Click events table
CREATE TABLE clicks (
    id SERIAL PRIMARY KEY,
    link_id INTEGER REFERENCES links(id),
    timestamp TIMESTAMP DEFAULT NOW(),
    referrer TEXT,
    user_agent TEXT,
    ip_address INET,
    country VARCHAR(2),
    device_type VARCHAR(50),
    browser VARCHAR(50),
    os VARCHAR(50),
    utm_source VARCHAR(255),
    utm_medium VARCHAR(255),
    utm_campaign VARCHAR(255),
    utm_content VARCHAR(255)
);

-- Indexes for performance
CREATE INDEX idx_links_slug ON links(slug);
CREATE INDEX idx_links_campaign ON links(campaign_id);
CREATE INDEX idx_clicks_link_id ON clicks(link_id);
CREATE INDEX idx_clicks_timestamp ON clicks(timestamp);
CREATE INDEX idx_clicks_campaign ON clicks(utm_campaign);
CREATE INDEX idx_clicks_source ON clicks(utm_source);