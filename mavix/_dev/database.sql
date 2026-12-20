-- ============================================================
-- Mavi (mavix-ai.com.br) — Banco de dados (OPCIONAL)
-- ------------------------------------------------------------
-- IMPORTANTE: o site é 100% ESTÁTICO (HTML/CSS/JS) e NÃO precisa
-- de banco de dados para funcionar. O painel admin.html lê o
-- arquivo data/analytics.json, e o formulário é apenas simulação.
--
-- Este arquivo é um ESQUEMA INICIAL para quando você quiser
-- capturar leads do formulário e eventos de rastreamento em um
-- backend (PHP/Node/Python + MySQL/MariaDB).
--
-- Compatível com MySQL 5.7+ / MariaDB 10.3+.
-- ============================================================

SET NAMES utf8mb4;
SET time_zone = '-03:00';

CREATE DATABASE IF NOT EXISTS mavix
  CHARACTER SET utf8mb4
  COLLATE utf8mb4_unicode_ci;
USE mavix;

-- Leads capturados pelo formulário de contato
CREATE TABLE IF NOT EXISTS leads (
  id          INT UNSIGNED NOT NULL AUTO_INCREMENT,
  nome        VARCHAR(120) NOT NULL,
  email       VARCHAR(190) NOT NULL,
  empresa     VARCHAR(120) DEFAULT NULL,
  segmento    VARCHAR(80)  DEFAULT NULL,
  mensagem    TEXT,
  origem      VARCHAR(40)  DEFAULT 'site',
  utm_source  VARCHAR(120) DEFAULT NULL,
  utm_medium  VARCHAR(120) DEFAULT NULL,
  utm_campaign VARCHAR(120) DEFAULT NULL,
  criado_em   TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP,
  PRIMARY KEY (id),
  KEY idx_email (email),
  KEY idx_criado (criado_em)
) ENGINE=InnoDB;

-- Eventos de rastreamento (cliques no WhatsApp/telefone, conversões)
CREATE TABLE IF NOT EXISTS eventos (
  id          INT UNSIGNED NOT NULL AUTO_INCREMENT,
  evento      VARCHAR(60) NOT NULL,      -- ex.: whatsapp_click, telefone_click, formulario_enviado
  categoria   VARCHAR(40) DEFAULT NULL,
  url         VARCHAR(255) DEFAULT NULL,
  user_agent  VARCHAR(255) DEFAULT NULL,
  criado_em   TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP,
  PRIMARY KEY (id),
  KEY idx_evento (evento),
  KEY idx_criado (criado_em)
) ENGINE=InnoDB;

-- Snapshot diário de métricas (para alimentar o painel admin.html)
CREATE TABLE IF NOT EXISTS metricas_diarias (
  id      INT UNSIGNED NOT NULL AUTO_INCREMENT,
  data    DATE NOT NULL,
  metrica VARCHAR(60) NOT NULL,          -- ex.: acessos, visitantes_unicos, leads, conversoes
  valor   INT NOT NULL DEFAULT 0,
  PRIMARY KEY (id),
  UNIQUE KEY uq_data_metrica (data, metrica)
) ENGINE=InnoDB;
