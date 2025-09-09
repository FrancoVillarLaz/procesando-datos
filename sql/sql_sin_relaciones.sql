-- test_modulo.accesses definition

CREATE TABLE `accesses` (
  `id` bigint NOT NULL AUTO_INCREMENT,
  `access_type` enum('ENTRADA','RE_INGRESO','SALIDA') NOT NULL,
  `created_at` datetime(6) DEFAULT NULL,
  `pdf_name` varchar(255) DEFAULT NULL,
  `nomina_id` bigint NOT NULL,
  PRIMARY KEY (`id`),
  KEY `FK936jmvqyutsani6isnexetnwd` (`nomina_id`),
  CONSTRAINT `FK936jmvqyutsani6isnexetnwd` FOREIGN KEY (`nomina_id`) REFERENCES `nominas` (`id`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;

-- test_modulo.activities definition

CREATE TABLE `activities` (
  `id` bigint NOT NULL AUTO_INCREMENT,
  `activity_name` varchar(255) DEFAULT NULL,
  PRIMARY KEY (`id`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;

-- test_modulo.amenities definition

CREATE TABLE `amenities` (
  `id` bigint NOT NULL AUTO_INCREMENT,
  `activo` bit(1) DEFAULT NULL,
  `capacidad_maxima` int DEFAULT NULL,
  `descripcion` varchar(255) NOT NULL,
  `duracion_reserva` int NOT NULL,
  `establecimiento_id` bigint NOT NULL,
  `estado` bit(1) NOT NULL,
  `mensaje` varchar(255) NOT NULL,
  `nombre_amenitie` varchar(50) NOT NULL,
  `precio` double DEFAULT NULL,
  `ubicacion` varchar(255) NOT NULL,
  `url_reglamento` varchar(255) NOT NULL,
  `usuario_creador_id` bigint NOT NULL,
  PRIMARY KEY (`id`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;

-- test_modulo.amenities_servicios definition

CREATE TABLE `amenities_servicios` (
  `amenitie_id` bigint NOT NULL,
  `servicio_id` bigint NOT NULL,
  PRIMARY KEY (`amenitie_id`,`servicio_id`),
  KEY `FK9p1un1upj69hdcixrkkv0a3xq` (`servicio_id`),
  CONSTRAINT `FK9p1un1upj69hdcixrkkv0a3xq` FOREIGN KEY (`servicio_id`) REFERENCES `servicios` (`id`),
  CONSTRAINT `FKb4h9alxibjyy85kwwut02rm1b` FOREIGN KEY (`amenitie_id`) REFERENCES `amenities` (`id`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;

-- test_modulo.archivos definition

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
  UNIQUE KEY `UKnih7wmy45fqswuhunkuotviyb` (`nombre_guardado`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;

-- test_modulo.categorias definition

CREATE TABLE `categorias` (
  `id` bigint NOT NULL AUTO_INCREMENT,
  `active` bit(1) DEFAULT NULL,
  `nombre` varchar(255) NOT NULL,
  `usuario_creador` bigint DEFAULT NULL,
  PRIMARY KEY (`id`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;

-- test_modulo.company_token definition

CREATE TABLE `company_token` (
  `id` bigint NOT NULL AUTO_INCREMENT,
  `access_token` varchar(255) DEFAULT NULL,
  `code_verifier` varchar(255) DEFAULT NULL,
  `token_expiration_date` bigint DEFAULT NULL,
  `mercadopago_id` varchar(255) DEFAULT NULL,
  `company` varchar(255) DEFAULT NULL,
  `public_key` varchar(255) DEFAULT NULL,
  `refresh_token` varchar(255) DEFAULT NULL,
  PRIMARY KEY (`id`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;

-- test_modulo.credits_historial definition

CREATE TABLE `credits_historial` (
  `id` bigint NOT NULL AUTO_INCREMENT,
  `buy_date` datetime(6) NOT NULL,
  `created_at` datetime(6) DEFAULT NULL,
  `credit_type` varchar(50) NOT NULL,
  `credits` int NOT NULL,
  `operation_type` varchar(10) NOT NULL,
  `payment_method` varchar(50) DEFAULT NULL,
  `transaction_id` varchar(100) DEFAULT NULL,
  `updated_at` datetime(6) DEFAULT NULL,
  `user_id` bigint NOT NULL,
  PRIMARY KEY (`id`),
  UNIQUE KEY `UK9p0g6r4jv2iigoem4rcouay06` (`transaction_id`),
  KEY `idx_user_id` (`user_id`),
  KEY `idx_credit_type` (`credit_type`),
  KEY `idx_buy_date` (`buy_date`),
  KEY `idx_operation_type` (`operation_type`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;

-- test_modulo.descuentos definition

CREATE TABLE `descuentos` (
  `id` bigint NOT NULL AUTO_INCREMENT,
  `active` bit(1) DEFAULT NULL,
  `porcentaje` double NOT NULL,
  `precio_descuento` double DEFAULT NULL,
  PRIMARY KEY (`id`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;

-- test_modulo.dia_horario definition

CREATE TABLE `dia_horario` (
  `id` bigint NOT NULL AUTO_INCREMENT,
  `activo` bit(1) DEFAULT NULL,
  `dia_semana` enum('DOMINGO','JUEVES','LUNES','MARTES','MIERCOLES','SABADO','VIERNES') NOT NULL,
  `hora_fin` time(6) NOT NULL,
  `hora_inicio` time(6) NOT NULL,
  `amenitie_id` bigint NOT NULL,
  PRIMARY KEY (`id`),
  KEY `FKio0uurmd5qtwy8bb7g2yt3rve` (`amenitie_id`),
  CONSTRAINT `FKio0uurmd5qtwy8bb7g2yt3rve` FOREIGN KEY (`amenitie_id`) REFERENCES `amenities` (`id`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;

-- test_modulo.empresa_operario definition

CREATE TABLE `empresa_operario` (
  `id` bigint NOT NULL AUTO_INCREMENT,
  `active` bit(1) DEFAULT NULL,
  `created_at` datetime(6) DEFAULT NULL,
  `activity_id` bigint NOT NULL,
  `empresa_id` bigint NOT NULL,
  `operario_id` bigint NOT NULL,
  PRIMARY KEY (`id`),
  KEY `FKa4ubqkrtnhfswvu1nx7qpehh4` (`activity_id`),
  KEY `FKs3c6odwr40w2x5ykwwltfkfjl` (`empresa_id`),
  KEY `FK54lgffmr9jpger5c4b4xq1sij` (`operario_id`),
  CONSTRAINT `FK54lgffmr9jpger5c4b4xq1sij` FOREIGN KEY (`operario_id`) REFERENCES `operarios` (`id`),
  CONSTRAINT `FKa4ubqkrtnhfswvu1nx7qpehh4` FOREIGN KEY (`activity_id`) REFERENCES `activities` (`id`),
  CONSTRAINT `FKs3c6odwr40w2x5ykwwltfkfjl` FOREIGN KEY (`empresa_id`) REFERENCES `empresas` (`id`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;

-- test_modulo.empresas definition

CREATE TABLE `empresas` (
  `id` bigint NOT NULL AUTO_INCREMENT,
  `created_at` datetime(6) DEFAULT NULL,
  `cuit` varchar(255) NOT NULL,
  `name` varchar(255) NOT NULL,
  `razon_social` varchar(255) NOT NULL,
  `usuario_id` bigint NOT NULL,
  PRIMARY KEY (`id`),
  UNIQUE KEY `UKn7eoj3klpbnacndhifwyhxpso` (`cuit`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;

-- test_modulo.establecimientos definition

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

-- test_modulo.historial_archivo definition

CREATE TABLE `historial_archivo` (
  `id` varchar(255) NOT NULL,
  `file_type` enum('COMPROBANTE_PAGO_PDF','NOMINA_ASEGURADOS_PDF','POLIZA_PDF') DEFAULT NULL,
  `upload_date` date DEFAULT NULL,
  `url` varchar(255) DEFAULT NULL,
  `policy_id` varchar(255) NOT NULL,
  PRIMARY KEY (`id`),
  KEY `FKlg9pgtxcyqnhu28g8dp2xoxnc` (`policy_id`),
  CONSTRAINT `FKlg9pgtxcyqnhu28g8dp2xoxnc` FOREIGN KEY (`policy_id`) REFERENCES `polizas_particulares` (`id`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;

-- test_modulo.imagen definition

CREATE TABLE `imagen` (
  `id` bigint NOT NULL AUTO_INCREMENT,
  `activo` bit(1) DEFAULT NULL,
  `nombre_guardado` varchar(255) DEFAULT NULL,
  `nombre_original` varchar(255) DEFAULT NULL,
  `url` varchar(255) NOT NULL,
  `amenitie_id` bigint DEFAULT NULL,
  PRIMARY KEY (`id`),
  KEY `FKlnaljos8iso6mjyq6nu9cerv6` (`amenitie_id`),
  CONSTRAINT `FKlnaljos8iso6mjyq6nu9cerv6` FOREIGN KEY (`amenitie_id`) REFERENCES `amenities` (`id`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;


-- test_modulo.nomina_poliza definition

CREATE TABLE `nomina_poliza` (
  `id` bigint NOT NULL AUTO_INCREMENT,
  `fecha_vencimiento` date DEFAULT NULL,
  `nomina_id` bigint DEFAULT NULL,
  `poliza_id` varchar(255) DEFAULT NULL,
  PRIMARY KEY (`id`),
  UNIQUE KEY `uk_nomina_poliza` (`nomina_id`,`poliza_id`),
  KEY `FK66twn7fw7xhw1ctjpw9l6rw6t` (`poliza_id`),
  CONSTRAINT `FK66twn7fw7xhw1ctjpw9l6rw6t` FOREIGN KEY (`poliza_id`) REFERENCES `polizas_particulares` (`id`),
  CONSTRAINT `FKbm5643o7r5xu41w4wpkfdyi5o` FOREIGN KEY (`nomina_id`) REFERENCES `nominas` (`id`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;

-- test_modulo.nominas definition

CREATE TABLE `nominas` (
  `id` bigint NOT NULL AUTO_INCREMENT,
  `created_at` datetime(6) DEFAULT NULL,
  `district_id` bigint NOT NULL,
  `income_type` enum('EMPRESA','INNCOME','POLIZA_PARTICULAR','VISITA') NOT NULL,
  `status` enum('ACTIVO','ELIMINADO','INACTIVO') DEFAULT NULL,
  `user_id` bigint NOT NULL,
  `activity_id` bigint NOT NULL,
  `operario_id` bigint NOT NULL,
  PRIMARY KEY (`id`),
  KEY `FKuxx9qbflhbxhe6tu8w56g1nv` (`activity_id`),
  KEY `FKga0erse666es7yh591txi4txw` (`operario_id`),
  CONSTRAINT `FKga0erse666es7yh591txi4txw` FOREIGN KEY (`operario_id`) REFERENCES `operarios` (`id`),
  CONSTRAINT `FKuxx9qbflhbxhe6tu8w56g1nv` FOREIGN KEY (`activity_id`) REFERENCES `activities` (`id`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;

-- test_modulo.notification_destinatarios definition

CREATE TABLE `notification_destinatarios` (
  `notification_id` varchar(255) NOT NULL,
  `destinatario` varchar(255) DEFAULT NULL,
  KEY `FKbf6ewipkqw4qayjn8fw2mii9m` (`notification_id`),
  CONSTRAINT `FKbf6ewipkqw4qayjn8fw2mii9m` FOREIGN KEY (`notification_id`) REFERENCES `notifications` (`id`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;

-- test_modulo.notifications definition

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

-- test_modulo.obras definition

CREATE TABLE `obras` (
  `id` bigint NOT NULL AUTO_INCREMENT,
  `created_at` datetime(6) DEFAULT NULL,
  `description` varchar(255) DEFAULT NULL,
  `district_id` bigint NOT NULL,
  `end_date` date NOT NULL,
  `worker_foreman_id` bigint DEFAULT NULL,
  `location` varchar(255) NOT NULL,
  `project_name` varchar(255) NOT NULL,
  `start_date` date NOT NULL,
  `status` enum('ACTIVO','EN_PAUSA','FINALIZADO','PENDIENTE_INICIO') DEFAULT NULL,
  `company_id` bigint NOT NULL,
  PRIMARY KEY (`id`),
  KEY `FKqhucajspue0f2dngjyntgpf0g` (`company_id`),
  CONSTRAINT `FKqhucajspue0f2dngjyntgpf0g` FOREIGN KEY (`company_id`) REFERENCES `empresas` (`id`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;

-- test_modulo.obras_operarios definition

CREATE TABLE `obras_operarios` (
  `id` bigint NOT NULL AUTO_INCREMENT,
  `created_at` datetime(6) DEFAULT NULL,
  `project_id` bigint NOT NULL,
  `worker_id` bigint NOT NULL,
  PRIMARY KEY (`id`),
  KEY `FK1bt89rmum1k5fumtyio2d0ami` (`project_id`),
  KEY `FK738gfpn6f55oxlswg68hifou8` (`worker_id`),
  CONSTRAINT `FK1bt89rmum1k5fumtyio2d0ami` FOREIGN KEY (`project_id`) REFERENCES `obras` (`id`),
  CONSTRAINT `FK738gfpn6f55oxlswg68hifou8` FOREIGN KEY (`worker_id`) REFERENCES `operarios` (`id`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;

-- test_modulo.operarios definition

CREATE TABLE `operarios` (
  `id` bigint NOT NULL AUTO_INCREMENT,
  `created_at` datetime(6) DEFAULT NULL,
  `date_of_birth` varchar(255) DEFAULT NULL,
  `document_number` varchar(255) NOT NULL,
  `document_type` enum('CEDULA','CUIL','CUIT','DNI','PASAPORTE') NOT NULL,
  `email` varchar(255) DEFAULT NULL,
  `first_name` varchar(255) NOT NULL,
  `last_name` varchar(255) NOT NULL,
  `phone` varchar(255) DEFAULT NULL,
  PRIMARY KEY (`id`),
  UNIQUE KEY `UK1mrlchuh9ch2ixcdbgj912s8j` (`document_number`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;

-- test_modulo.payment_entity definition

CREATE TABLE `payment_entity` (
  `id` bigint NOT NULL AUTO_INCREMENT,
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
  `payment_id` varchar(255) DEFAULT NULL,
  `status` varchar(255) NOT NULL,
  `status_detail` varchar(255) NOT NULL,
  `transaction_amount` double DEFAULT NULL,
  PRIMARY KEY (`id`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;

-- test_modulo.pdfs definition

CREATE TABLE `pdfs` (
  `id` bigint NOT NULL AUTO_INCREMENT,
  `creation_date` datetime(6) NOT NULL,
  `name` varchar(255) NOT NULL,
  `nombre_guardado` varchar(255) DEFAULT NULL,
  `nombre_original` varchar(255) DEFAULT NULL,
  `pdf_type` enum('EXPERTA','SANCOR') NOT NULL,
  PRIMARY KEY (`id`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;

-- test_modulo.polizas_particulares definition

CREATE TABLE `polizas_particulares` (
  `id` varchar(255) NOT NULL,
  `district_id` bigint DEFAULT NULL,
  `end_date` date NOT NULL,
  `insurance_company` varchar(255) NOT NULL,
  `insured_payroll_pdf_url` varchar(255) DEFAULT NULL,
  `payment_receipt_pdf_url` varchar(255) DEFAULT NULL,
  `policy_number` varchar(255) NOT NULL,
  `policy_pdf_url` varchar(255) DEFAULT NULL,
  `policy_state` enum('ACTIVO','ELIMINADO','INACTIVO') NOT NULL,
  `policy_process_status` enum('ACEPTADO','EN_PROCESO','EXPIRADO','RECHAZADO') NOT NULL,
  `start_date` date NOT NULL,
  `user_id` bigint DEFAULT NULL,
  PRIMARY KEY (`id`),
  UNIQUE KEY `UKonqlm422npi9qf3ff9kj37po5` (`policy_number`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;

-- test_modulo.productos definition

CREATE TABLE `productos` (
  `id` bigint NOT NULL AUTO_INCREMENT,
  `active` bit(1) DEFAULT NULL,
  `asist_medico_farmacia` double DEFAULT NULL,
  `cobertura` varchar(255) DEFAULT NULL,
  `logo_url` varchar(255) DEFAULT NULL,
  `modalidad` varchar(255) DEFAULT NULL,
  `muerte_invalidez` double DEFAULT NULL,
  `nombre` varchar(255) NOT NULL,
  `precio` double NOT NULL,
  `sepelio` double DEFAULT NULL,
  `categoria_id` bigint NOT NULL,
  `descuento` bigint DEFAULT NULL,
  PRIMARY KEY (`id`),
  UNIQUE KEY `UK89bppsxisq62runkwvtk5u980` (`descuento`),
  KEY `FK2fwq10nwymfv7fumctxt9vpgb` (`categoria_id`),
  CONSTRAINT `FK2fwq10nwymfv7fumctxt9vpgb` FOREIGN KEY (`categoria_id`) REFERENCES `categorias` (`id`),
  CONSTRAINT `FK8h5gcyvbmfnqx9bavj1nwu2it` FOREIGN KEY (`descuento`) REFERENCES `descuentos` (`id`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;

-- test_modulo.reserva_servicio definition

CREATE TABLE `reserva_servicio` (
  `id` bigint NOT NULL AUTO_INCREMENT,
  `activo` bit(1) DEFAULT NULL,
  `valor_servicio` double DEFAULT NULL,
  `reserva_id` bigint NOT NULL,
  `servicio_id` bigint NOT NULL,
  PRIMARY KEY (`id`),
  KEY `FK1m1v80hd3i5kd1b4rgj7pft1b` (`reserva_id`),
  KEY `FKc3qblaywuh9alupaly7tyy266` (`servicio_id`),
  CONSTRAINT `FK1m1v80hd3i5kd1b4rgj7pft1b` FOREIGN KEY (`reserva_id`) REFERENCES `reservas` (`id`),
  CONSTRAINT `FKc3qblaywuh9alupaly7tyy266` FOREIGN KEY (`servicio_id`) REFERENCES `servicios` (`id`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;

-- test_modulo.reservas definition

CREATE TABLE `reservas` (
  `id` bigint NOT NULL AUTO_INCREMENT,
  `activo` bit(1) DEFAULT NULL,
  `estado` tinyint NOT NULL,
  `fecha` date NOT NULL,
  `fecha_creacion` datetime(6) NOT NULL,
  `hora_fin` time(6) NOT NULL,
  `hora_inicio` time(6) NOT NULL,
  `precio_final` double DEFAULT NULL,
  `usuario_id` bigint NOT NULL,
  `amenitie_id` bigint NOT NULL,
  PRIMARY KEY (`id`),
  KEY `FKc2ydt8jekpomk56vpciecmjb8` (`amenitie_id`),
  CONSTRAINT `FKc2ydt8jekpomk56vpciecmjb8` FOREIGN KEY (`amenitie_id`) REFERENCES `amenities` (`id`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;

-- test_modulo.roles definition

CREATE TABLE `roles` (
  `id` bigint NOT NULL AUTO_INCREMENT,
  `description` varchar(255) DEFAULT NULL,
  `name` varchar(255) NOT NULL,
  PRIMARY KEY (`id`),
  UNIQUE KEY `UK_ofx66keruapi6vyqpv6f2or37` (`name`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;

-- test_modulo.servicios definition

CREATE TABLE `servicios` (
  `id` bigint NOT NULL AUTO_INCREMENT,
  `activo` bit(1) DEFAULT NULL,
  `descripcion` varchar(255) NOT NULL,
  `establecimiento_id` bigint DEFAULT NULL,
  `nombre_servicio` varchar(50) NOT NULL,
  `obligatoriedad` bit(1) NOT NULL,
  `valor` double DEFAULT NULL,
  PRIMARY KEY (`id`)
) ENGINE=InnoDB AUTO_INCREMENT=2 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;

-- test_modulo.user_credit_types definition

CREATE TABLE `user_credit_types` (
  `id` bigint NOT NULL AUTO_INCREMENT,
  `credit_type` varchar(255) DEFAULT NULL,
  `credits` int DEFAULT NULL,
  `state` bit(1) NOT NULL,
  `total_credits_added` int DEFAULT NULL,
  `user_id` bigint DEFAULT NULL,
  PRIMARY KEY (`id`),
  KEY `FKd4jgun439yg7nc2536s71i6we` (`user_id`),
  CONSTRAINT `FKd4jgun439yg7nc2536s71i6we` FOREIGN KEY (`user_id`) REFERENCES `user_credits` (`user_id`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;

-- test_modulo.user_credits definition

CREATE TABLE `user_credits` (
  `user_id` bigint NOT NULL,
  `last_updated` datetime(6) DEFAULT NULL,
  PRIMARY KEY (`user_id`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;

-- test_modulo.user_roles definition

CREATE TABLE `user_roles` (
  `user_id` bigint NOT NULL,
  `role_id` bigint NOT NULL,
  PRIMARY KEY (`user_id`,`role_id`),
  KEY `FKh8ciramu9cc9q3qcqiv4ue8a6` (`role_id`),
  CONSTRAINT `FKh8ciramu9cc9q3qcqiv4ue8a6` FOREIGN KEY (`role_id`) REFERENCES `roles` (`id`),
  CONSTRAINT `FKhfh9dx7w3ubf1co1vdev94g3f` FOREIGN KEY (`user_id`) REFERENCES `users` (`id`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;

-- test_modulo.users definition

CREATE TABLE `users` (
  `id` bigint NOT NULL AUTO_INCREMENT,
  `account_non_expired` bit(1) NOT NULL,
  `account_non_locked` bit(1) NOT NULL,
  `apellido` varchar(255) NOT NULL,
  `credentials_non_expired` bit(1) NOT NULL,
  `documento` varchar(255) NOT NULL,
  `email` varchar(255) NOT NULL,
  `enabled` bit(1) NOT NULL,
  `establecimiento_id` bigint NOT NULL,
  `genero` varchar(255) NOT NULL,
  `lote` varchar(255) DEFAULT NULL,
  `manzana` varchar(255) DEFAULT NULL,
  `nombre` varchar(255) NOT NULL,
  `password` varchar(255) NOT NULL,
  `username` varchar(255) NOT NULL,
  PRIMARY KEY (`id`),
  UNIQUE KEY `UK_6dotkott2kjsp8vw4d0m25fb7` (`email`),
  UNIQUE KEY `UK_r43af9ap4edm43mmtq01oddj6` (`username`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;


-- cambie lo del varchar de establecimiento_id a bigint pero hay que checkear/refactorizar el modulo donde se utilisa el campo (Auth modul)