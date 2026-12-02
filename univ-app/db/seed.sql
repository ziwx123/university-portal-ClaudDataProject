INSERT INTO departments (name, description, icon) VALUES
 ('Département d''Informatique', 'Formation en développement logiciel, bases de données, réseaux, systèmes d''exploitation, cloud computing et intelligence artificielle. Licence, Master et projets de fin d''études (données fictives).', '💻'),
 ('Département de Mathématiques', 'Analyse, algèbre, probabilités et statistiques, avec des passerelles vers la science des données.', '📐'),
 ('Département de Physique', 'Physique fondamentale et appliquée, électronique et instrumentation.', '⚛️'),
 ('Département de Génie Électrique', 'Automatique, électrotechnique et systèmes embarqués.', '⚡')
ON CONFLICT (name) DO NOTHING;

INSERT INTO announcements (title, content) VALUES
 ('Rentrée universitaire 2026/2027', 'La rentrée aura lieu le 14 septembre. Les emplois du temps seront affichés sur le site (annonce fictive).'),
 ('Inscription aux masters Informatique', 'Les inscriptions en Master Cloud Computing et Systèmes Intelligents sont ouvertes (annonce fictive).'),
 ('Journée portes ouvertes', 'Le département d''Informatique organise une journée portes ouvertes avec des ateliers de programmation (annonce fictive).');
