-- =======================
-- CREACIÓN DE TABLAS BASE
-- =======================

-- Tabla de establecimientos 
CREATE TABLE `establecimientos` (
  `id` bigint NOT NULL AUTO_INCREMENT,
  `cuit` varchar(20) NOT NULL,
  `domicilio` varchar(200) NOT NULL,
  `email` varchar(100) NOT NULL,
  `fecha_creacion` datetime(6) NOT NULL,
  `localidad` varchar(50) NOT NULL,
  `pais` varchar(50) NOT NULL,
  `provincia` varchar(50) NOT NULL,
  `razon_social` varchar(100) NOT NULL,
  `telefono` varchar(15) NOT NULL,
  PRIMARY KEY (`id`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;

-- Tabla de roles
CREATE TABLE `roles` (
  `id` bigint NOT NULL AUTO_INCREMENT,
  `name` varchar(255) NOT NULL,
  `description` varchar(255) DEFAULT NULL,
  PRIMARY KEY (`id`),
  UNIQUE KEY `UK_name` (`name`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;

-- Tabla de actividades
CREATE TABLE `activities` (
  `id` bigint NOT NULL AUTO_INCREMENT,
  `activity_name` varchar(255) NOT NULL,
  PRIMARY KEY (`id`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;

-- Tabla de nóminas
CREATE TABLE `nominas` (
  `id` bigint NOT NULL AUTO_INCREMENT,
  `document_number` varchar(255) NOT NULL,
  `document_type` enum('CEDULA','CUIL','CUIT','DNI','PASAPORTE') NOT NULL,
  `first_name` varchar(255) NOT NULL,
  `last_name` varchar(255) NOT NULL,
  `nomina_date` datetime(6) DEFAULT NULL,
  PRIMARY KEY (`id`),
  UNIQUE KEY `UK_document_establecimiento` (`document_number`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;

-- Tabla de usuarios 
CREATE TABLE `users` (
  `id` bigint NOT NULL AUTO_INCREMENT,
  `account_non_expired` bit(1) NOT NULL,
  `account_non_locked` bit(1) NOT NULL,
  `apellido` varchar(255) NOT NULL,
  `credentials_non_expired` bit(1) NOT NULL,
  `documento` varchar(255) NOT NULL,
  `email` varchar(255) NOT NULL,
  `enabled` bit(1) NOT NULL,
  `establecimiento_id` bigint NOT NULL, -- REFACTOR EN ENTIDAD DE USERS COMO LES VAS A PONER STRITNG FRANCO GIL
  `lote` varchar(255) DEFAULT NULL,
  `manzana` varchar(255) DEFAULT NULL,
  `nombre` varchar(255) NOT NULL,
  `password` varchar(255) NOT NULL,
  `username` varchar(255) NOT NULL,
  `genero` varchar(255) NOT NULL,
  PRIMARY KEY (`id`),
  UNIQUE KEY `UK_email` (`email`),
  UNIQUE KEY `UK_username` (`username`),
  UNIQUE KEY `UK_documento_establecimiento` (`documento`, `establecimiento_id`),
  CONSTRAINT `FK_users_establecimiento` FOREIGN KEY (`establecimiento_id`) REFERENCES `establecimientos` (`id`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;

-- =======================
-- TABLAS DE RELACIONES
-- =======================

-- Tabla intermedia usuarios-roles
CREATE TABLE `user_roles` (
  `user_id` bigint NOT NULL,
  `role_id` bigint NOT NULL,
  PRIMARY KEY (`user_id`, `role_id`),
  KEY `FK_user_roles_role` (`role_id`),
  CONSTRAINT `FK_user_roles_user` FOREIGN KEY (`user_id`) REFERENCES `users` (`id`) ON DELETE CASCADE,
  CONSTRAINT `FK_user_roles_role` FOREIGN KEY (`role_id`) REFERENCES `roles` (`id`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;

-- Tabla usuarios-nóminas 
CREATE TABLE `users_nominas` (
  `id` bigint NOT NULL AUTO_INCREMENT,
  `user_id` bigint NOT NULL,
  `nomina_id` bigint NOT NULL,
  `activity_id` bigint NOT NULL,
  `income_type` enum('INNCOME','POLIZA_PARTICULAR','VISITA') NOT NULL,
  `status` enum('ACTIVE','INACTIVE','SUSPENDED','DELETED') NOT NULL DEFAULT 'ACTIVE',
  PRIMARY KEY (`id`),
  UNIQUE KEY `UK_user_nomina_activity` (`user_id`, `nomina_id`, `activity_id`),
  CONSTRAINT `FK_users_nominas_user` FOREIGN KEY (`user_id`) REFERENCES `users` (`id`) ON DELETE CASCADE,
  CONSTRAINT `FK_users_nominas_nomina` FOREIGN KEY (`nomina_id`) REFERENCES `nominas` (`id`),
  CONSTRAINT `FK_users_nominas_activity` FOREIGN KEY (`activity_id`) REFERENCES `activities` (`id`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;

-- =======================
-- SISTEMA DE CRÉDITOS
-- =======================

-- Tabla base de créditos de usuario
CREATE TABLE `user_credits` (
  `user_id` bigint NOT NULL,
  `total_credits` int NOT NULL DEFAULT 0,
  `last_updated` datetime(6) NOT NULL DEFAULT CURRENT_TIMESTAMP(6) ON UPDATE CURRENT_TIMESTAMP(6),
  `fecha_creacion` datetime(6) NOT NULL DEFAULT CURRENT_TIMESTAMP(6),
  PRIMARY KEY (`user_id`),
  CONSTRAINT `FK_user_credits_user` FOREIGN KEY (`user_id`) REFERENCES `users` (`id`) ON DELETE CASCADE,
  CONSTRAINT `chk_total_credits_positive` CHECK (`total_credits` >= 0)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;

-- Tipos de créditos por usuario
CREATE TABLE `user_credit_types` (
  `id` bigint NOT NULL AUTO_INCREMENT,
  `user_id` bigint NOT NULL,
  `credit_type` int NOT NULL,
  `credits` int NOT NULL DEFAULT 0,
  `total_credits_added` int NOT NULL DEFAULT 0,
  `state` bit(1) NOT NULL DEFAULT b'1',
  PRIMARY KEY (`id`),
  UNIQUE KEY `UK_user_credit_type` (`user_id`, `credit_type`),
  CONSTRAINT `FK_user_credit_types_user_credits` FOREIGN KEY (`user_id`) REFERENCES `user_credits` (`user_id`) ON DELETE CASCADE,
  CONSTRAINT `chk_credits_positive` CHECK (`credits` >= 0),
  CONSTRAINT `chk_total_added_positive` CHECK (`total_credits_added` >= 0)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;

-- Historial de créditos 
CREATE TABLE `credits_historial` (
   `id` bigint NOT NULL AUTO_INCREMENT,
  `buy_date` datetime(6) NOT NULL,
  `created_at` datetime(6) DEFAULT NULL,
  `credit_type` varchar(50) NOT NULL,
  `credits` int NOT NULL,
  `operation_type` varchar(10) NOT NULL,
  `payment_method` varchar(50) DEFAULT NULL,
  `transaction_id` varchar(100) NOT NULL,
  `updated_at` datetime(6) DEFAULT NULL,
  `user_id` bigint NOT NULL,
  PRIMARY KEY (`id`),
  UNIQUE KEY `UK_transaction_id` (`transaction_id`),
  CONSTRAINT `FK_credits_historial_user` FOREIGN KEY (`user_id`) REFERENCES `users` (`id`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;

-- =======================
-- SISTEMA DE ACCESOS
-- =======================

-- Tabla de accesos 
CREATE TABLE `accesses` (
 `id` bigint NOT NULL AUTO_INCREMENT,
  `access_date` datetime(6) DEFAULT NULL,
  `origin_type` enum('ENTRADA','RE_INGRESO','SALIDA') NOT NULL,
  `pdf_name` varchar(255) DEFAULT NULL,
  `user_id` bigint NOT NULL,
  `nomina_id` bigint NOT NULL,
  PRIMARY KEY (`id`),
  CONSTRAINT `FK_accesses_user` FOREIGN KEY (`user_id`) REFERENCES `users` (`id`),
  CONSTRAINT `FK_accesses_nomina` FOREIGN KEY (`nomina_id`) REFERENCES `nominas` (`id`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;

-- =======================
-- SISTEMA DE PRODUCTOS
-- =======================

-- Categorías
CREATE TABLE `categorias` (
  `id` bigint NOT NULL AUTO_INCREMENT,
  `active` bit(1) DEFAULT NULL,
  `nombre` varchar(255) NOT NULL,
  `usuario_creador` bigint DEFAULT NULL,
  PRIMARY KEY (`id`),
  UNIQUE KEY `UK_nombre` (`nombre`),
  CONSTRAINT `FK_categorias_usuario_creador` FOREIGN KEY (`usuario_creador`) REFERENCES `users` (`id`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;

-- Descuentos
CREATE TABLE `descuentos` (
  `id` bigint NOT NULL AUTO_INCREMENT,
  `active` bit(1) DEFAULT NULL,
  `porcentaje` double NOT NULL,
  `precio_descuento` double DEFAULT NULL,
  PRIMARY KEY (`id`),
  CONSTRAINT `chk_porcentaje_valid` CHECK (`porcentaje` >= 0 AND `porcentaje` <= 100)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;

-- Productos 
CREATE TABLE `productos` (
  `id` bigint NOT NULL AUTO_INCREMENT,
  `nombre` varchar(255) NOT NULL,
  `description` text DEFAULT NULL,
  `precio` decimal(10,2) NOT NULL,
  `cobertura` varchar(255) DEFAULT NULL,
  `modalidad` varchar(255) DEFAULT NULL,
  `muerte_invalidez` decimal(10,2) DEFAULT NULL,
  `asist_medico_farmacia` decimal(10,2) DEFAULT NULL,
  `sepelio` decimal(10,2) DEFAULT NULL,
  `logo_url` varchar(255) DEFAULT NULL,
  `active` bit(1) NOT NULL DEFAULT b'1',
  `categoria_id` bigint NOT NULL,
  `descuento_id` bigint DEFAULT NULL,
  `usuario_creador` bigint DEFAULT NULL,
  PRIMARY KEY (`id`),
  UNIQUE KEY `UK_nombre_categoria` (`nombre`, `categoria_id`),
  CONSTRAINT `FK_productos_categoria` FOREIGN KEY (`categoria_id`) REFERENCES `categorias` (`id`),
  CONSTRAINT `FK_productos_descuento` FOREIGN KEY (`descuento_id`) REFERENCES `descuentos` (`id`),
  CONSTRAINT `FK_productos_usuario_creador` FOREIGN KEY (`usuario_creador`) REFERENCES `users` (`id`),
  CONSTRAINT `chk_precio_positive` CHECK (`precio` > 0)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;

-- =======================
-- SISTEMA DE ARCHIVOS
-- =======================

-- Archivos 
CREATE TABLE `archivos` (
  `id` bigint NOT NULL AUTO_INCREMENT,
  `categoria` varchar(255) DEFAULT NULL,
  `fecha_subida` datetime(6) DEFAULT NULL,
  `nombre_guardado` varchar(255) NOT NULL,
  `nombre_original` varchar(255) NOT NULL,
  `referencia_id` bigint DEFAULT NULL,
  `tamanio` bigint DEFAULT NULL,
  `tipo` varchar(255) NOT NULL,
  PRIMARY KEY (`id`),
  UNIQUE KEY `UK_nombre_guardado` (`nombre_guardado`),
  CONSTRAINT `chk_tamanio_positive` CHECK (`tamanio` > 0)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;

-- actualizar PDF




















-- =======================
-- SISTEMA DE PAGOS
-- =======================

-- Entidades de pago
CREATE TABLE `payment_entity` (
  `database_id` bigint NOT NULL AUTO_INCREMENT,
  `currency_id` varchar(255) NOT NULL,
  `date_approved` varchar(255) NOT NULL,
  `date_created` varchar(255) NOT NULL,
  `description` varchar(255) NOT NULL,
  `commission` double DEFAULT NULL,
  `net_received_amount` double DEFAULT NULL,
  `payer_email` varchar(255) NOT NULL,
  `payer_identification_number` varchar(255) NOT NULL,
  `payer_identification_type` varchar(255) NOT NULL,
  `payment_method_id` varchar(255) NOT NULL,
  `payment_type_id` varchar(255) NOT NULL,
  `payment_id` bigint DEFAULT NULL,
  `status` varchar(255) NOT NULL,
  `status_detail` varchar(255) NOT NULL,
  `transaction_amount` double NOT NULL,
  PRIMARY KEY (`database_id`),
  UNIQUE KEY `UK_payment_id` (`payment_id`),
  CONSTRAINT `chk_transaction_amount_positive` CHECK (`transaction_amount` > 0)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;

-- Tokens de empresa
CREATE TABLE `company_token` (
  `id` bigint NOT NULL AUTO_INCREMENT,
  `access_token` varchar(255) DEFAULT NULL,
  `code_verifier` varchar(255) DEFAULT NULL,
  `token_expiration_date` datetime(6) DEFAULT NULL,
  `mercadopago_id` bigint DEFAULT NULL,
  `company` varchar(255) DEFAULT NULL,
  `refresh_token` varchar(255) DEFAULT NULL,
  PRIMARY KEY (`id`),
  UNIQUE KEY `UK_company_mercadopago` (`company`, `mercadopago_id`),
  KEY `idx_expiration_date` (`token_expiration_date`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;

-- =======================
-- SISTEMA DE NOTIFICACIONES
-- =======================

-- Notificaciones
CREATE TABLE `notifications` (
  `id` varchar(255) NOT NULL,
  `canal` enum('EMAIL','IN_APP_NOTIFICATION','PUSH_NOTIFICATION','SMS','WHATSAPP') NOT NULL,
  `estado` enum('CANCELADO','ENVIADO','FALLIDO','PENDIENTE','PROGRAMADO','REINTENTANDO') NOT NULL,
  `fecha_actualizacion` datetime(6) DEFAULT NULL,
  `fecha_creacion` datetime(6) NOT NULL,
  `fecha_envio` datetime(6) DEFAULT NULL,
  `intentos` int DEFAULT NULL,
  `mensaje` text,
  `mensaje_error` text,
  `metadata` json DEFAULT NULL,
  `programar_para` datetime(6) DEFAULT NULL,
  `titulo` varchar(255) NOT NULL,
  PRIMARY KEY (`id`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;

-- Destinatarios de notificaciones
CREATE TABLE `notification_destinatarios` (
  `id` bigint NOT NULL AUTO_INCREMENT,
  `notification_id` varchar(255) NOT NULL,
  `destinatario` varchar(255) DEFAULT NULL,
  PRIMARY KEY (`id`),
  CONSTRAINT `FK_notification_destinatarios_notification` FOREIGN KEY (`notification_id`) REFERENCES `notifications` (`id`) ON DELETE CASCADE
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;



-- Roles básicos
INSERT INTO `roles` (`name`, `description`) VALUES
('ADMIN', 'Administrador del sistema'),
('PROPIETARIO', 'Usuario estándar'),
('GUARDIA', 'Guardia'),
('ESTABLECIMIENTO', ''),
('EMPRESA', '');

-- Configuración inicial
SET foreign_key_checks = 1;