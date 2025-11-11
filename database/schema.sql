-- PostgreSQL schema for HydroLife
CREATE EXTENSION IF NOT EXISTS "uuid-ossp";

CREATE TABLE IF NOT EXISTS users (
    id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
    name TEXT NOT NULL,
    email TEXT UNIQUE NOT NULL,
    password_hash TEXT NOT NULL,
    created_at TIMESTAMPTZ NOT NULL DEFAULT NOW()
);

CREATE TABLE IF NOT EXISTS personal_data (
    user_id UUID PRIMARY KEY REFERENCES users(id) ON DELETE CASCADE,
    height_cm NUMERIC(5,2),
    weight_kg NUMERIC(5,2),
    age INT,
    sex TEXT CHECK (sex IN ('masculino','feminino','outro')),
    smoker BOOLEAN DEFAULT FALSE,
    activity_level TEXT CHECK (activity_level IN ('sedentario','leve','moderado','intenso')),
    updated_at TIMESTAMPTZ NOT NULL DEFAULT NOW()
);

CREATE TABLE IF NOT EXISTS daily_goal (
    user_id UUID PRIMARY KEY REFERENCES users(id) ON DELETE CASCADE,
    liters NUMERIC(5,2) NOT NULL,
    updated_at TIMESTAMPTZ NOT NULL DEFAULT NOW()
);

CREATE TABLE IF NOT EXISTS water_intake (
    id BIGSERIAL PRIMARY KEY,
    user_id UUID REFERENCES users(id) ON DELETE CASCADE,
    quantity_ml INT NOT NULL CHECK (quantity_ml > 0),
    taken_at TIMESTAMPTZ NOT NULL DEFAULT NOW()
);

CREATE INDEX IF NOT EXISTS idx_water_intake_user_time ON water_intake(user_id, taken_at);

CREATE TABLE IF NOT EXISTS alerts (
    id BIGSERIAL PRIMARY KEY,
    user_id UUID REFERENCES users(id) ON DELETE CASCADE,
    at_time TIME NOT NULL,
    message TEXT DEFAULT 'Hora de beber água! 💧',
    enabled BOOLEAN DEFAULT TRUE,
    created_at TIMESTAMPTZ NOT NULL DEFAULT NOW()
);

-- Views for reporting
CREATE OR REPLACE VIEW v_daily_summary AS
SELECT user_id,
       date_trunc('day', taken_at) AS day,
       SUM(quantity_ml) AS total_ml
FROM water_intake
GROUP BY user_id, date_trunc('day', taken_at);

CREATE OR REPLACE VIEW v_monthly_summary AS
SELECT user_id,
       date_trunc('month', taken_at) AS month,
       SUM(quantity_ml) AS total_ml
FROM water_intake
GROUP BY user_id, date_trunc('month', taken_at);