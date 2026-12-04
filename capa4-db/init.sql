CREATE TABLE IF NOT EXISTS equipos (
    id SERIAL PRIMARY KEY,
    nombre VARCHAR(100) NOT NULL,
    categoria VARCHAR(50) NOT NULL,
    serie VARCHAR(50) UNIQUE NOT NULL,
    cantidad INT NOT NULL CHECK (cantidad >= 0),
    creado_en TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

INSERT INTO equipos (nombre, categoria, serie, cantidad) VALUES
('Switch Cisco Catalyst 2960', 'Redes', 'CSC-2960-01', 4),
('Osciloscopio Digital Tektronix', 'Electrónica', 'TEK-2024-88', 2),
('Servidor Dell PowerEdge R740', 'Cómputo', 'DLL-R740-15', 1)
ON CONFLICT (serie) DO NOTHING;
