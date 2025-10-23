-- =====================================================================
-- USERS  (Django default table: auth_user)
-- =====================================================================
INSERT INTO auth_user (password, is_superuser, username, first_name, last_name, email, is_staff, is_active, date_joined)
VALUES
('pbkdf2_sha256$1000000$4To6sTfUpBS5GMiR11vQMB$gsUPRmzmfDNoF9ESWE7/5J0Ie0tlOSk9sFYOOEN7Ozo=', 0, 'konobar1', 'Marko', 'Markovic', 'marko@example.com', 0, 1, NOW()),
('pbkdf2_sha256$1000000$4To6sTfUpBS5GMiR11vQMB$gsUPRmzmfDNoF9ESWE7/5J0Ie0tlOSk9sFYOOEN7Ozo=', 0, 'konobar2', 'Jovan', 'Jovic', 'jovan@example.com', 0, 1, NOW()),
('pbkdf2_sha256$1000000$4To6sTfUpBS5GMiR11vQMB$gsUPRmzmfDNoF9ESWE7/5J0Ie0tlOSk9sFYOOEN7Ozo=', 0, 'menadzer1', 'Milan', 'Petrovic', 'milan@example.com', 1, 1, NOW()),
('pbkdf2_sha256$1000000$4To6sTfUpBS5GMiR11vQMB$gsUPRmzmfDNoF9ESWE7/5J0Ie0tlOSk9sFYOOEN7Ozo=', 0, 'admin1', 'Ana', 'Nikolic', 'ana@example.com', 1, 1, NOW()),
('pbkdf2_sha256$1000000$4To6sTfUpBS5GMiR11vQMB$gsUPRmzmfDNoF9ESWE7/5J0Ie0tlOSk9sFYOOEN7Ozo=', 0, 'konobar3', 'Sara', 'Ilic', 'sara@example.com', 0, 1, NOW());

-- =====================================================================
-- ZAPOSLENI
-- =====================================================================
INSERT INTO zaposleni (user_id, tip)
VALUES
(2, 'K'),
(3, 'K'),
(4, 'M'),
(5, 'A'),
(6, 'K');

-- =====================================================================
-- TIP_ARTIKLA
-- =====================================================================
INSERT INTO tip_artikla (naziv)
VALUES
('Kafa'),
('Pivo'),
('Viski');

-- =====================================================================
-- ARTIKAL
-- =====================================================================
INSERT INTO artikal (tip_artikla_id, naziv, cena, velicina_serviranja, kolicina_na_stanju)
VALUES
(1, 'Espresso', 150, '100ml', 50),
(1, 'Cappuccino', 200, '200ml', 40),
(1, 'Latte', 250, '250ml', 30),
(2, 'Lav Premijum', 300, '500ml', 80),
(2, 'Salto IPA', 350, '500ml', 60),
(2, 'Hoegarden', 400, '500ml', 50),
(3, 'Jack Daniels', 600, '50ml', 25),
(3, 'Jameson', 550, '50ml', 15);

-- =====================================================================
-- DOSTAVA
-- =====================================================================
INSERT INTO dostava (artikal_id, kolicina, status)
VALUES
(8, 30, 'U TOKU'),
(4, 10, 'U TOKU');

-- =====================================================================
-- POLJE
-- =====================================================================
INSERT INTO polje (x, y)
VALUES
(0, 0),
(0, 9),
(4, 1),
(6, 1),
(7, 5);

-- =====================================================================
-- STO
-- =====================================================================
INSERT INTO sto (polje_id)
VALUES
(1),
(2),
(3),
(4),
(5);

-- =====================================================================
-- REZERVACIJA
-- =====================================================================
INSERT INTO rezervacija (sto_id, datum_vreme, ime, status)
VALUES
(1, '2025-10-30 18:00:00', 'Petar Petrovic', 'U TOKU');

-- =====================================================================
-- RACUN
-- =====================================================================
INSERT INTO racun (konobar_id, sto_id, status)
VALUES
(2, 1, 'O'),
(3, 1, 'Z'),
(2, 3, 'Z');

-- =====================================================================
-- STAVKA
-- =====================================================================
INSERT INTO stavka (racun_id, artikal_id, kolicina, cena)
VALUES
(1, 1, 2, 300),
(1, 4, 3, 900),
(1, 5, 2, 700),
(2, 7, 2, 1200),
(3, 8, 1, 550);

-- =====================================================================
-- RECENZIJA
-- =====================================================================
INSERT INTO recenzija (racun_id, konobar_id, ocena)
VALUES
(1, 2, 4),
(2, 3, 5),
(3, 2, 3);

-- =====================================================================
-- SMENA
-- =====================================================================
INSERT INTO smena (konobar_id, datum, broj_smene)
VALUES
(2, '2025-10-20', 1),
(3, '2025-10-20', 2),
(6, '2025-10-21', 1),
(2, '2025-10-22', 2),
(3, '2025-10-22', 1);
