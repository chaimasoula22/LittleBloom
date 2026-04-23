
CREATE DATABASE IF NOT EXISTS littlebloom;
USE littlebloom;


CREATE TABLE IF NOT EXISTS utilisateurs (
    id INT PRIMARY KEY AUTO_INCREMENT,
    nom VARCHAR(50) NOT NULL,
    email VARCHAR(100) UNIQUE NOT NULL,
    mot_de_passe VARCHAR(255) NOT NULL,  
    role ENUM('admin', 'enseignant', 'parent') DEFAULT 'parent',
    date_creation TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    dernier_acces TIMESTAMP NULL,
    actif BOOLEAN DEFAULT TRUE
);


CREATE TABLE IF NOT EXISTS enfants (
    id INT PRIMARY KEY AUTO_INCREMENT,
    nom VARCHAR(50) NOT NULL,
    prenom VARCHAR(50) NOT NULL,
    date_naissance DATE NOT NULL,
    genre ENUM('M', 'F') NOT NULL,
    adresse TEXT,
    telephone_parent VARCHAR(20),
    email_parent VARCHAR(100),
    date_inscription DATE DEFAULT CURRENT_DATE,
    classe_id INT,
    utilisateur_parent_id INT,  
    actif BOOLEAN DEFAULT TRUE,
    notes TEXT,
    INDEX idx_nom (nom, prenom),
    FOREIGN KEY (utilisateur_parent_id) REFERENCES utilisateurs(id) ON DELETE SET NULL
);


CREATE TABLE IF NOT EXISTS classes (
    id INT PRIMARY KEY AUTO_INCREMENT,
    nom_classe VARCHAR(50) NOT NULL UNIQUE,  
    capacite_max INT DEFAULT 20,
    age_min INT,
    age_max INT,
    description TEXT,
    actif BOOLEAN DEFAULT TRUE
);

ALTER TABLE enfants 
ADD CONSTRAINT fk_enfant_classe 
FOREIGN KEY (classe_id) REFERENCES classes(id) ON DELETE SET NULL;


CREATE TABLE IF NOT EXISTS enseignants (
    id INT PRIMARY KEY AUTO_INCREMENT,
    utilisateur_id INT UNIQUE,  
    nom VARCHAR(50) NOT NULL,
    prenom VARCHAR(50) NOT NULL,
    specialite VARCHAR(100),
    telephone VARCHAR(20),
    email VARCHAR(100),
    date_embauche DATE,
    classe_principale_id INT,
    actif BOOLEAN DEFAULT TRUE,
    FOREIGN KEY (utilisateur_id) REFERENCES utilisateurs(id) ON DELETE CASCADE,
    FOREIGN KEY (classe_principale_id) REFERENCES classes(id) ON DELETE SET NULL
);


CREATE TABLE IF NOT EXISTS presences (
    id INT PRIMARY KEY AUTO_INCREMENT,
    enfant_id INT NOT NULL,
    date DATE NOT NULL,
    status ENUM('present', 'absent', 'retard', 'justifie') DEFAULT 'present',
    heure_arrivee TIME,
    heure_depart TIME,
    motif_absence TEXT,
    justificatif BOOLEAN DEFAULT FALSE,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (enfant_id) REFERENCES enfants(id) ON DELETE CASCADE,
    UNIQUE KEY unique_presence (enfant_id, date),
    INDEX idx_date (date),
    INDEX idx_status (status)
);

CREATE TABLE IF NOT EXISTS paiements (
    id INT PRIMARY KEY AUTO_INCREMENT,
    enfant_id INT NOT NULL,
    mois DATE NOT NULL,  
    montant_total DECIMAL(10,2) NOT NULL,
    montant_paye DECIMAL(10,2) DEFAULT 0,
    status ENUM('paye', 'non_paye', 'partiel', 'en_retard') DEFAULT 'non_paye',
    date_echeance DATE NOT NULL,
    date_paiement DATE,
    mode_paiement ENUM('especes', 'carte', 'cheque', 'virement') NULL,
    reference_transaction VARCHAR(100),
    notes TEXT,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
    FOREIGN KEY (enfant_id) REFERENCES enfants(id) ON DELETE CASCADE,
    INDEX idx_mois (mois),
    INDEX idx_status (status)
);


CREATE TABLE IF NOT EXISTS sante (
    id INT PRIMARY KEY AUTO_INCREMENT,
    enfant_id INT NOT NULL,
    type_alerte ENUM('allergie', 'maladie', 'medicament', 'autre') NOT NULL,
    description TEXT NOT NULL,
    severite ENUM('faible', 'moyenne', 'elevee', 'urgent') DEFAULT 'moyenne',
    date_enregistrement DATE DEFAULT CURRENT_DATE,
    date_fin DATE,  
    actif BOOLEAN DEFAULT TRUE,
    notes_medicales TEXT,
    FOREIGN KEY (enfant_id) REFERENCES enfants(id) ON DELETE CASCADE,
    INDEX idx_type (type_alerte),
    INDEX idx_actif (actif)
);


CREATE TABLE IF NOT EXISTS evenements (
    id INT PRIMARY KEY AUTO_INCREMENT,
    titre VARCHAR(100) NOT NULL,
    description TEXT,
    date_evenement DATE NOT NULL,
    heure_debut TIME,
    heure_fin TIME,
    type ENUM('reunion', 'fete', 'sortie', 'atelier', 'autre') DEFAULT 'autre',
    classe_concernee_id INT,  
    created_by INT,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (classe_concernee_id) REFERENCES classes(id) ON DELETE SET NULL,
    FOREIGN KEY (created_by) REFERENCES utilisateurs(id) ON DELETE SET NULL,
    INDEX idx_date (date_evenement)
);


CREATE TABLE IF NOT EXISTS notes_maitresses (
    id INT PRIMARY KEY AUTO_INCREMENT,
    enfant_id INT NOT NULL,
    enseignant_id INT NOT NULL,
    date_note DATE DEFAULT CURRENT_DATE,
    note TEXT NOT NULL,
    type_note ENUM('comportement', 'progres', 'probleme', 'general') DEFAULT 'general',
    visible_parent BOOLEAN DEFAULT TRUE,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (enfant_id) REFERENCES enfants(id) ON DELETE CASCADE,
    FOREIGN KEY (enseignant_id) REFERENCES enseignants(id) ON DELETE CASCADE,
    INDEX idx_date (date_note),
    INDEX idx_enfant (enfant_id)
);


CREATE TABLE IF NOT EXISTS activites_quotidiennes (
    id INT PRIMARY KEY AUTO_INCREMENT,
    classe_id INT NOT NULL,
    date DATE NOT NULL,
    activite_matin TEXT,
    activite_apres_midi TEXT,
    repas TEXT,
    sieste BOOLEAN DEFAULT FALSE,
    observations TEXT,
    created_by INT,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (classe_id) REFERENCES classes(id) ON DELETE CASCADE,
    FOREIGN KEY (created_by) REFERENCES utilisateurs(id) ON DELETE SET NULL,
    UNIQUE KEY unique_journal (classe_id, date)
);


CREATE TABLE IF NOT EXISTS logs_activite (
    id INT PRIMARY KEY AUTO_INCREMENT,
    utilisateur_id INT,
    action VARCHAR(255) NOT NULL,
    table_concernee VARCHAR(50),
    enregistrement_id INT,
    details TEXT,
    ip_adresse VARCHAR(45),
    date_action TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (utilisateur_id) REFERENCES utilisateurs(id) ON DELETE SET NULL,
    INDEX idx_date (date_action),
    INDEX idx_utilisateur (utilisateur_id)
);