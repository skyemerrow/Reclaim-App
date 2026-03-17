CREATE DATABASE visitrhodeisland;
USE DATABASE visitrhodeisland;

CREATE TABLE events 
(id INT AUTO_INCREMENT PRIMARY KEY, 
source VARCHAR(255), 
title VARCHAR(255), 
start_date VARCHAR(255), 
end_date VARCHAR(255), 
city VARCHAR(255), 
admission VARCHAR(255), 
link TEXT);