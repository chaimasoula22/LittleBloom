
INSERT INTO classes (nom_classe, capacite_max, age_min, age_max, description) 
VALUES
('Preschool', 25, 2, 3, 'Section des petits (2-3 ans)'),
('Junior', 25, 3, 4, 'Section des moyens (3-4 ans)'),


INSERT INTO utilisateurs (nom, email, mot_de_passe, role)
 VALUES
('Admin System', 'admin@littlebloom.com', '123456', 'admin'),
('Sophie Martin', 'sophie.martin@littlebloom.com', '123456', 'enseignant'),



INSERT INTO enseignants (utilisateur_id, nom, prenom, specialite, telephone, email, date_embauche, classe_principale_id) 
VALUES
(2, 'Martin', 'Sophie', 'Petite enfance', '0612345678', 'sophie.martin@littlebloom.com', '2024-09-01', 1);


INSERT INTO enfants (nom, prenom, date_naissance, genre, telephone_parent, email_parent, classe_id, utilisateur_parent_id) 
VALUES
('Taher', 'Mejri', '2021-05-15', 'M', '0623456789', 'parent.mejri@email.com', 1, NULL),
('Salma', 'Mejri', '2022-03-20', 'F', '0623456789', 'parent.mejri@email.com', 1, NULL),
('Mohammed', 'Soula', '2021-08-10', 'M', '0634567890', 'parent.soula@email.com', 2, 3),
('Chayma', 'Soula', '2022-11-25', 'F', '0634567890', 'parent.soula@email.com', 2, 3),
('Youssef', 'Ben Ali', '2021-01-12', 'M', '0645678901', 'ahmed.benali@email.com', 3, 4);


INSERT INTO presences (enfant_id, date, status, heure_arrivee, heure_depart)
 VALUES
(1, '2026-01-02', 'present', '08:30', '16:30'),
(2, '2026-01-02', 'absent', NULL, NULL),
(3, '2026-01-02', 'retard', '09:45', '16:30'),


INSERT INTO paiements (enfant_id, mois, montant_total, montant_paye, status, date_echeance, date_paiement, mode_paiement) 
VALUES
(1, '2026-01-01', 250.00, 250.00, 'paye', '2026-01-10', '2026-01-05', 'virement'),
(2, '2026-01-01', 250.00, 0, 'non_paye', '2026-01-10', NULL, NULL),




INSERT INTO sante (enfant_id, type_alerte, description, severite, date_enregistrement) 
VALUES
(1, 'allergie', 'Allergie aux arachides - Éviter tout produit contenant des cacahuètes', 'elevee', '2026-01-01'),
(3, 'maladie', 'Asthme - Nécessite inhalateur en cas de crise', 'moyenne', '2026-01-01'),


INSERT INTO evenements (titre, description, date_evenement, heure_debut, heure_fin, type) 
VALUES
('Réunion Parents-Enseignants', 'Présentation des objectifs pédagogiques du semestre', '2026-01-15', '17:00', '19:00', 'reunion'),
('Fête des Rois', 'Goûter et activités sur le thème de la galette des rois', '2026-01-08', '15:30', '17:00', 'fete'),



INSERT INTO notes_maitresses (enfant_id, enseignant_id, note, type_note) 
VALUES
(1, 1, 'Taher est très sociable et participe bien aux activités de groupe.', 'comportement'),
(3, 1, 'Mohammed montre de bonnes capacités en dessin et coloriage.', 'progres'),


INSERT INTO activites_quotidiennes (classe_id, date, activite_matin, activite_apres_midi, repas, sieste) 
VALUES
(1, '2026-01-02', 'Jeux libres + Chansons', 'Pâte à modeler', 'Purée légumes + compote', TRUE),
(2, '2026-01-02', 'Activité lecture + Dessin', 'Jeux extérieurs', 'Poisson + riz + fruit', TRUE);