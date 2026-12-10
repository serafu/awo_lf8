-- --------------------------------------------------------
-- Host:                         127.0.0.1
-- Server version:               13.1.2-MariaDB - MariaDB Server
-- Server OS:                    Win64
-- HeidiSQL Version:             12.21.0.7344
-- --------------------------------------------------------

/*!40101 SET @OLD_CHARACTER_SET_CLIENT=@@CHARACTER_SET_CLIENT */;
/*!40101 SET NAMES utf8 */;
/*!50503 SET NAMES utf8mb4 */;
/*!40103 SET @OLD_TIME_ZONE=@@TIME_ZONE */;
/*!40103 SET TIME_ZONE='+00:00' */;
/*!40014 SET @OLD_FOREIGN_KEY_CHECKS=@@FOREIGN_KEY_CHECKS, FOREIGN_KEY_CHECKS=0 */;
/*!40101 SET @OLD_SQL_MODE=@@SQL_MODE, SQL_MODE='NO_AUTO_VALUE_ON_ZERO' */;
/*!40111 SET @OLD_SQL_NOTES=@@SQL_NOTES, SQL_NOTES=0 */;

-- Dumping structure for table brainbuster.category
CREATE TABLE IF NOT EXISTS `category` (
  `category_id` int(10) unsigned NOT NULL AUTO_INCREMENT,
  `name` varchar(100) NOT NULL,
  PRIMARY KEY (`category_id`),
  UNIQUE KEY `name` (`name`)
) ENGINE=InnoDB AUTO_INCREMENT=5 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

-- Dumping data for table brainbuster.category: ~4 rows (approximately)
INSERT INTO `category` (`category_id`, `name`) VALUES
	(1, 'Geography'),
	(2, 'History'),
	(3, 'Astronomy'),
	(4, 'General Knowledge');

-- Dumping structure for table brainbuster.player
CREATE TABLE IF NOT EXISTS `player` (
  `player_id` int(10) unsigned NOT NULL AUTO_INCREMENT,
  `username` varchar(50) NOT NULL,
  `password_hash` varchar(255) NOT NULL,
  PRIMARY KEY (`player_id`),
  UNIQUE KEY `username` (`username`)
) ENGINE=InnoDB AUTO_INCREMENT=5 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

-- Dumping data for table brainbuster.player: ~4 rows (approximately)
INSERT INTO `player` (`player_id`, `username`, `password_hash`) VALUES
	(5, 'Fab', 'temp'),
	(6, 'Serafu', 'temp'),
	(7, 'Bob', 'temp'),
	(8, 'Vlad', 'temp');

-- Dumping structure for table brainbuster.questions
CREATE TABLE IF NOT EXISTS `questions` (
  `question_id` int(10) unsigned NOT NULL AUTO_INCREMENT,
  `category_id` int(10) unsigned NOT NULL,
  `question_text` text NOT NULL,
  `answer_a` varchar(500) NOT NULL,
  `answer_b` varchar(500) NOT NULL,
  `answer_c` varchar(500) NOT NULL,
  `answer_d` varchar(500) NOT NULL,
  `correct_answer` enum('A','B','C','D') NOT NULL,
  PRIMARY KEY (`question_id`),
  KEY `category_id` (`category_id`),
  CONSTRAINT `1` FOREIGN KEY (`category_id`) REFERENCES `category` (`category_id`)
) ENGINE=InnoDB AUTO_INCREMENT=20 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

-- Dumping data for table brainbuster.questions: ~17 rows (approximately)
INSERT INTO `questions` (`question_id`, `category_id`, `question_text`, `answer_a`, `answer_b`, `answer_c`, `answer_d`, `correct_answer`) VALUES
	(3, 1, 'Which continent is the largest?', 'Africa', 'Europe', 'Asia', 'North America', 'C'),
	(4, 1, 'Which language is spoken in Brazil?', 'Spanish', 'Portuguese', 'French', 'Italian', 'B'),
	(5, 1, 'What is the capital of Germany?', 'Munich', 'Frankfurt', 'Hamburg', 'Berlin', 'D'),
	(6, 1, 'What is the capital of France?', 'Berlin', 'Paris', 'Madrid', 'Rome', 'B'),
	(7, 1, 'How many continents exist?', '5', '6', '7', '8', 'C'),
	(8, 2, 'When was Goldman Sachs established?', '1869', '1895', '1901', '1914', 'A'),
	(9, 2, 'Who was the first President of the Weimar Republic?', 'Paul von Hindenburg', 'Friedrich Ebert', 'Konrad Adenauer', 'Otto von Bismarck', 'B'),
	(10, 2, 'Who invented the automobile?', 'Henry Ford', 'Karl Benz', 'Nikola Tesla', 'Rudolf Diesel', 'B'),
	(11, 2, 'Did some Civil War ships use cotton for armor?', 'Yes', 'No', 'Only submarines', 'Only British ships', 'A'),
	(12, 3, 'What planet is closest to the Sun?', 'Venus', 'Earth', 'Mercury', 'Mars', 'C'),
	(13, 3, 'How many colors are in a rainbow?', '5', '6', '7', '8', 'C'),
	(14, 4, 'What color is pure water?', 'Blue', 'Green', 'Colorless', 'Yellow', 'C'),
	(15, 4, 'What color is Sonic the Hedgehog?', 'Red', 'Green', 'Blue', 'Yellow', 'C'),
	(16, 4, 'Which company created Xbox?', 'Sony', 'Nintendo', 'Microsoft', 'Sega', 'C'),
	(17, 4, 'Who is Mario\'s brother?', 'Bowser', 'Wario', 'Yoshi', 'Luigi', 'D'),
	(18, 4, 'Who is the CEO of Tesla?', 'Tim Cook', 'Elon Musk', 'Jeff Bezos', 'Mark Zuckerberg', 'B'),
	(19, 4, 'What is one main function of the human heart?', 'Producing oxygen', 'Filtering food', 'Pumping blood', 'Producing hormones', 'C');

-- Dumping structure for table brainbuster.scores
CREATE TABLE IF NOT EXISTS `scores` (
  `score_id` int(10) unsigned NOT NULL AUTO_INCREMENT,
  `player_id` int(10) unsigned NOT NULL,
  `points` int(10) unsigned NOT NULL DEFAULT 0,
  `played_at` timestamp NOT NULL DEFAULT current_timestamp(),
  PRIMARY KEY (`score_id`),
  KEY `player_id` (`player_id`),
  CONSTRAINT `1` FOREIGN KEY (`player_id`) REFERENCES `player` (`player_id`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

-- Dumping data for table brainbuster.scores: ~0 rows (approximately)

/*!40103 SET TIME_ZONE=IFNULL(@OLD_TIME_ZONE, 'system') */;
/*!40101 SET SQL_MODE=IFNULL(@OLD_SQL_MODE, '') */;
/*!40014 SET FOREIGN_KEY_CHECKS=IFNULL(@OLD_FOREIGN_KEY_CHECKS, 1) */;
/*!40101 SET CHARACTER_SET_CLIENT=@OLD_CHARACTER_SET_CLIENT */;
/*!40111 SET SQL_NOTES=IFNULL(@OLD_SQL_NOTES, 1) */;
