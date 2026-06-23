BEGIN TRANSACTION;
CREATE TABLE "Cliente" (
	"id_cliente"	INTEGER NOT NULL,
	"Nome"	TEXT NOT NULL,
	"Cognome"	TEXT NOT NULL,
	"Data_di_Nascita"	TEXT NOT NULL,
	"Genere"	TEXT NOT NULL,
	"Telefono"	TEXT NOT NULL,
	"Altezza"	REAL NOT NULL,
	"Data_inizio"	TEXT NOT NULL,
	"id_utente"	INTEGER UNIQUE,
	"Codice_Cliente"	TEXT NOT NULL UNIQUE,
	PRIMARY KEY("id_cliente" AUTOINCREMENT),
	FOREIGN KEY("id_utente") REFERENCES "Utente"("id_utente"),
	CONSTRAINT "Check_Genere" CHECK("Genere" IN ('M', 'F', 'Altro')),
	CONSTRAINT "Check_Telefono" CHECK(LENGTH("Telefono") = 10 AND "Telefono" GLOB '[0-9]*')
);
INSERT INTO "Cliente" VALUES(9,'Paolino','Bottiglieri','2006-04-24','M','3887560458',168.0,'2006-04-20',13,'');
INSERT INTO "Cliente" VALUES(11,'Paolino','Bottiglieri','2006-02-24','M','3856895487',168.0,'2024-01-21',NULL,'scrypt:32768:8:1$Cj6sXnIrFmVeGrta$0ab407f52dc13206b5c9db70a36294304a352e2524e85787f4cedab649374b1c6162384f98299a293496ea7aa1415e5634622c9a225d94821c698bb3ea6bcc27');
CREATE TABLE "Foto_Progresso" (
	"id_foto"	INTEGER NOT NULL,
	"Data_foto"	TEXT,
	"Foto"	BLOB,
	"Id_Cliente"	INTEGER NOT NULL,
	PRIMARY KEY("id_foto" AUTOINCREMENT),
	FOREIGN KEY("Id_Cliente") REFERENCES "Cliente"("id_cliente")
);
CREATE TABLE "Macchinario" (
    "Id_Macchinario" INTEGER NOT NULL,
    "Nome_Macchinario" TEXT NOT NULL UNIQUE,
    "Gruppo_Muscolare" TEXT NOT NULL,
    PRIMARY KEY("Id_Macchinario" AUTOINCREMENT),
    CONSTRAINT "Check_Gruppo_Muscolare" CHECK (
        "Gruppo_Muscolare" IN (
            'Petto',
            'Dorso',
            'Spalle',
            'Bicipiti',
            'Tricipiti',
            'Gambe',
            'Glutei',
            'Addome',
            'Polpacci',
            'Total Body'
        )
    )
);
INSERT INTO "Macchinario" VALUES(1,'Chest Press','Petto');
INSERT INTO "Macchinario" VALUES(2,'Panca Piana','Petto');
INSERT INTO "Macchinario" VALUES(3,'Panca Inclinata','Petto');
INSERT INTO "Macchinario" VALUES(4,'Pec Deck','Petto');
INSERT INTO "Macchinario" VALUES(5,'Croci ai Cavi','Petto');
INSERT INTO "Macchinario" VALUES(6,'Lat Machine','Dorso');
INSERT INTO "Macchinario" VALUES(7,'Rematore Macchina','Dorso');
INSERT INTO "Macchinario" VALUES(8,'Pulley Basso','Dorso');
INSERT INTO "Macchinario" VALUES(9,'T-Bar Row','Dorso');
INSERT INTO "Macchinario" VALUES(10,'Lat Machine Presa Stretta','Dorso');
INSERT INTO "Macchinario" VALUES(11,'Shoulder Press','Spalle');
INSERT INTO "Macchinario" VALUES(12,'Alzate Laterali','Spalle');
INSERT INTO "Macchinario" VALUES(13,'Alzate Frontali','Spalle');
INSERT INTO "Macchinario" VALUES(14,'Rear Delt Machine','Spalle');
INSERT INTO "Macchinario" VALUES(15,'Arnold Press','Spalle');
INSERT INTO "Macchinario" VALUES(16,'Curl Bilanciere','Bicipiti');
INSERT INTO "Macchinario" VALUES(17,'Curl Manubri','Bicipiti');
INSERT INTO "Macchinario" VALUES(18,'Curl Scott','Bicipiti');
INSERT INTO "Macchinario" VALUES(19,'Curl ai Cavi','Bicipiti');
INSERT INTO "Macchinario" VALUES(20,'Hammer Curl','Bicipiti');
INSERT INTO "Macchinario" VALUES(21,'Pushdown Cavo','Tricipiti');
INSERT INTO "Macchinario" VALUES(22,'French Press','Tricipiti');
INSERT INTO "Macchinario" VALUES(23,'Dip Machine','Tricipiti');
INSERT INTO "Macchinario" VALUES(24,'Estensioni Sopra Testa','Tricipiti');
INSERT INTO "Macchinario" VALUES(25,'Kickback Manubri','Tricipiti');
INSERT INTO "Macchinario" VALUES(26,'Leg Press','Gambe');
INSERT INTO "Macchinario" VALUES(27,'Squat Rack','Gambe');
INSERT INTO "Macchinario" VALUES(28,'Leg Extension','Gambe');
INSERT INTO "Macchinario" VALUES(29,'Leg Curl','Gambe');
INSERT INTO "Macchinario" VALUES(30,'Hack Squat','Gambe');
INSERT INTO "Macchinario" VALUES(31,'Hip Thrust','Glutei');
INSERT INTO "Macchinario" VALUES(32,'Glute Machine','Glutei');
INSERT INTO "Macchinario" VALUES(33,'Cable Kickback','Glutei');
INSERT INTO "Macchinario" VALUES(34,'Abductor Machine','Glutei');
INSERT INTO "Macchinario" VALUES(35,'Step Up','Glutei');
INSERT INTO "Macchinario" VALUES(36,'Crunch Machine','Addome');
INSERT INTO "Macchinario" VALUES(37,'Plank','Addome');
INSERT INTO "Macchinario" VALUES(38,'Sit Up','Addome');
INSERT INTO "Macchinario" VALUES(39,'Leg Raise','Addome');
INSERT INTO "Macchinario" VALUES(40,'Ab Wheel','Addome');
INSERT INTO "Macchinario" VALUES(41,'Calf Raise','Polpacci');
INSERT INTO "Macchinario" VALUES(42,'Calf Machine Seduto','Polpacci');
INSERT INTO "Macchinario" VALUES(43,'Calf Machine In Piedi','Polpacci');
INSERT INTO "Macchinario" VALUES(44,'Calf Press','Polpacci');
INSERT INTO "Macchinario" VALUES(45,'Donkey Calf Raise','Polpacci');
INSERT INTO "Macchinario" VALUES(46,'Kettlebell Swing','Total Body');
INSERT INTO "Macchinario" VALUES(47,'Burpees','Total Body');
INSERT INTO "Macchinario" VALUES(48,'Battle Rope','Total Body');
INSERT INTO "Macchinario" VALUES(49,'Sled Push','Total Body');
INSERT INTO "Macchinario" VALUES(50,'Thruster','Total Body');
CREATE TABLE "Piano_Nutrizione" (
	"Id_piano"	INTEGER NOT NULL,
	"Descrizione"	TEXT,
	"Calorie_Giornaliere"	INTEGER NOT NULL,
	"Durata_Settimane"	INTEGER,
	"Note"	TEXT,
	"Id_Cliente"	INTEGER NOT NULL,
	"Peso_Iniziale"	REAL,
	"Obiettivo_Peso"	REAL,
	PRIMARY KEY("Id_piano" AUTOINCREMENT),
	FOREIGN KEY("Id_Cliente") REFERENCES "Cliente"("id_cliente"),
	CONSTRAINT "Check_Calorie_Giornaliere" CHECK("Calorie_Giornaliere" > 0),
	CONSTRAINT "Check_Durata_Settimane" CHECK("Durata_Settimane" > 0),
	CONSTRAINT "Check_Peso_Iniziale " CHECK("Peso_Iniziale" > 0),
	CONSTRAINT "Check_Obiettivo_Peso" CHECK("Obiettivo_Peso" > 0)
);
CREATE TABLE "Scheda" (
	"Id_Scheda"	INTEGER NOT NULL,
	"Descrizione"	TEXT,
	"Data_Inizio"	TEXT NOT NULL,
	"Durata_Sett"	INTEGER,
	"Note"	TEXT,
	"Id_Cliente"	INTEGER NOT NULL,
	"Orario_di_allenamento"	REAL,
	"Volte_Settimanali"	INTEGER NOT NULL, Giorni_Settimana TEXT,
	PRIMARY KEY("Id_Scheda" AUTOINCREMENT),
	FOREIGN KEY("Id_Cliente") REFERENCES "Cliente"("id_cliente"),
	CONSTRAINT "Check_Durata_Sett" CHECK("Durata_Sett" > 0)
);
INSERT INTO "Scheda" VALUES(3,'','2026-04-27',5,'',9,'11:00',3,'Martedì, Giovedì, Venerdì');
CREATE TABLE "Scheda_Macchinario" (
    "Id_Scheda_Macchinario" INTEGER NOT NULL,
    "Id_Scheda" INTEGER NOT NULL,
    "Id_Macchinario" INTEGER NOT NULL,
    "Serie" INTEGER NOT NULL,
    "Ripetizioni" INTEGER NOT NULL,
    "Recupero_Secondi" INTEGER,
    "Note" TEXT, Giorno TEXT,
    PRIMARY KEY("Id_Scheda_Macchinario" AUTOINCREMENT),
    FOREIGN KEY("Id_Scheda") REFERENCES "Scheda"("Id_Scheda"),
    FOREIGN KEY("Id_Macchinario") REFERENCES "Macchinario"("Id_Macchinario"),
    CONSTRAINT "Check_Serie" CHECK ("Serie" > 0),
    CONSTRAINT "Check_Ripetizioni" CHECK ("Ripetizioni" > 0),
    CONSTRAINT "Check_Recupero" CHECK ("Recupero_Secondi" >= 0));
INSERT INTO "Scheda_Macchinario" VALUES(29,3,1,3,10,90,'','Martedì');
INSERT INTO "Scheda_Macchinario" VALUES(30,3,2,3,6,118,'','Martedì');
INSERT INTO "Scheda_Macchinario" VALUES(31,3,12,3,12,90,'','Martedì');
INSERT INTO "Scheda_Macchinario" VALUES(32,3,11,3,8,120,'','Martedì');
INSERT INTO "Scheda_Macchinario" VALUES(33,3,6,3,10,90,'','Giovedì');
INSERT INTO "Scheda_Macchinario" VALUES(34,3,8,3,10,90,'','Giovedì');
INSERT INTO "Scheda_Macchinario" VALUES(35,3,7,3,8,90,'','Giovedì');
INSERT INTO "Scheda_Macchinario" VALUES(36,3,17,3,10,90,'','Giovedì');
INSERT INTO "Scheda_Macchinario" VALUES(37,3,20,3,8,89,'','Giovedì');
INSERT INTO "Scheda_Macchinario" VALUES(38,3,29,3,10,90,'','Venerdì');
INSERT INTO "Scheda_Macchinario" VALUES(39,3,28,3,12,90,'','Venerdì');
INSERT INTO "Scheda_Macchinario" VALUES(40,3,26,3,10,90,'','Venerdì');
CREATE TABLE "Utente" (
	"id_utente"	INTEGER,
	"UserName"	TEXT NOT NULL UNIQUE,
	"Password_hash"	TEXT NOT NULL,
	"Email"	TEXT UNIQUE,
	"Ruolo"	TEXT DEFAULT 'cliente',
	PRIMARY KEY("id_utente" AUTOINCREMENT)
);
INSERT INTO "Utente" VALUES(10,'Trainer','scrypt:32768:8:1$NeVH1byrdjcgHpoc$976d8bfa026faba793871825cb1474faf5d2fd227359f90af27190978cea25aefcf2f2bc4cc7c277b7360c387d2366018508f7cdc4c5cc01b9ea184ee1c84497','','admin');
INSERT INTO "Utente" VALUES(13,'pauzxvii','scrypt:32768:8:1$y6vSGqoVR4XUpoJe$37c9f1e9ef64fc5b4eb54304ef0ac9501ba2f35ac5c91bea57d0b8485cee918745f52cf2045692f033be52a69021eca04d7f57f19f491c7cb5a984946ef5bca1','paolinob2@libero.it','cliente');
DELETE FROM "sqlite_sequence";
INSERT INTO "sqlite_sequence" VALUES('Foto_Progresso',6);
INSERT INTO "sqlite_sequence" VALUES('Piano_Nutrizione',0);
INSERT INTO "sqlite_sequence" VALUES('Utente',13);
INSERT INTO "sqlite_sequence" VALUES('Scheda',3);
INSERT INTO "sqlite_sequence" VALUES('Cliente',11);
INSERT INTO "sqlite_sequence" VALUES('Macchinario',50);
INSERT INTO "sqlite_sequence" VALUES('Scheda_Macchinario',40);
COMMIT;
