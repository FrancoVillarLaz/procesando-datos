

-- ================================================
-- RELACIONES FALTANTES IDENTIFICADAS EN EL ESQUEMA
-- esto se aplicaria despues de levantar todos los modulos o de ejecutar el script que las crea "sql_sin_relaciones.sql" 
-- obviamente queda a criterio del futuro si esto funciona o no, pero me divertí comentando
-- ================================================


ALTER TABLE users
ADD CONSTRAINT fk_users_establecimientos
FOREIGN KEY (establecimiento_id) REFERENCES establecimientos(id);

ALTER TABLE amenities
ADD CONSTRAINT fk_amenities_establecimientos
FOREIGN KEY (establecimiento_id) REFERENCES establecimientos(id);

ALTER TABLE amenities
ADD CONSTRAINT fk_amenities_users_creador
FOREIGN KEY (usuario_creador_id) REFERENCES users(id);

ALTER TABLE servicios
ADD CONSTRAINT fk_servicios_establecimientos
--lo bueno es que eran pokitas
FOREIGN KEY (establecimiento_id) REFERENCES establecimientos(id);

ALTER TABLE categorias
ADD CONSTRAINT fk_categorias_users
FOREIGN KEY (usuario_creador) REFERENCES users(id);

ALTER TABLE reservas
ADD CONSTRAINT fk_reservas_users
FOREIGN KEY (usuario_id) REFERENCES users(id);

ALTER TABLE empresas
--pero siempre es bueno poner fks aunque sea a lo tonto
ADD CONSTRAINT fk_empresas_users
FOREIGN KEY (usuario_id) REFERENCES users(id);

ALTER TABLE obras
ADD CONSTRAINT fk_obras_operarios_foreman
FOREIGN KEY (worker_foreman_id) REFERENCES operarios(id);

-- son las 2.40 de la mañana
ALTER TABLE nominas
ADD CONSTRAINT fk_nominas_establecimientos
FOREIGN KEY (district_id) REFERENCES establecimientos(id);

ALTER TABLE obras
ADD CONSTRAINT fk_obras_establecimientos
FOREIGN KEY (district_id) REFERENCES establecimientos(id);

ALTER TABLE polizas_particulares
ADD CONSTRAINT fk_polizas_establecimientos
FOREIGN KEY (district_id) REFERENCES establecimientos(id);

ALTER TABLE nominas
ADD CONSTRAINT fk_nominas_users
FOREIGN KEY (user_id) REFERENCES users(id);

ALTER TABLE polizas_particulares
--no se que hago
ADD CONSTRAINT fk_polizas_particulares_users
FOREIGN KEY (user_id) REFERENCES users(id);


ALTER TABLE credits_historial
ADD CONSTRAINT fk_credits_historial_users
FOREIGN KEY (user_id) REFERENCES users(id);


-- Firma
-- U2VuYXBiIEl2eXluZSBZbm0=

-- Cifrado por la media vuelta del zodiaco, y guardado en la base de todo lo visible
-- Descifrar esto es más fácil que encontrar un bug en producción.

