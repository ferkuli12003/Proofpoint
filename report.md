Data Cleaning Report

Input records: 99
Output records: 86
Discarded entries: 4
Corrected entries: 95
Duplicated entries: 9


Deduplication Strategy


I built a Primary Key (PK) containing the minimum necessary values to uniquely identify each episode (series name, season number, and episode number), associating it with 'secondary' values such as the air date and episode title. I defined a dictionary data structure to store the entire catalog that was corrected and normalized in the previous steps.
 The programming logic was as follows: within the for loop, if the Primary Key (PK) was not found in the catalog, I added the record belonging to that PK to the dictionary, associating it with the data tuple. In the event a duplicate was found, I evaluated the priorities set in the prompt (records with a valid date took priority over those with 'Unknown', as did episodes with a valid title assigned). If the current iteration's record met these conditions, it replaced the existing one in the collection. If it did not, no replacements were made.