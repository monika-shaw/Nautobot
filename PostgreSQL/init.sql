CREATE TABLE devices (
    id SERIAL PRIMARY KEY,
    hostname VARCHAR(100),
    ip_address VARCHAR(50),
    device_type VARCHAR(50)
);

INSERT INTO devices (hostname, ip_address, device_type)
VALUES
('Router-1', '192.168.1.1', 'Router'),
('Switch-1', '192.168.1.2', 'Switch'),
('Firewall-1', '192.168.1.3', 'Firewall');

SELECT * FROM devices;