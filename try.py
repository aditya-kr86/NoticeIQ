from text_cleaner import clean_ocr_text

text = """ERINuNI 
Letter No.-
BEU/Exam/ 
S.No 
(ogI đecl, wlen at, qohoto uftr ore, e- 800091, faER, RT ) 
Bihar Engineering University, Patna 
2 
sh Floor, Examination Block, AKU 
Campus, Mithapur, Patna-800001, Bihar, India) 
3 
The academic schedule to be followed for 5th Semester of B.Tech/B.Arch (2023-27) 
courses for the current academic year (2025-26) is hereby notified as follows for necessary 
compliance by all concerned institutions/colleges: 
Activity 
/2026/Patna 
Commencement of Classes 
Mid Sem Examination 
NOTICE 
University Examination 
(End Semester) 
09.01.2026 
06.03.2026 to 13.03.2026 
Date 
14.05.2026 to 30.05.2026 
Note : If required, classes may be conducted online. 
Memo No.:-
BEU 
/Exam/ b4 2026/ Patna, 
Date: 
By Orderof the Vice-Chancellor 
Sd/ 
Examination Controller 
Bihar Engineering University 
Patna 
Dated:-
o|ol|oL6 
Copy to: - The Principal/Director of the concerned College with a request to ensure the 
compliance of the schedule. 
By Order of the Vice-Chancellor 
Examination Controller 
Bihar Engineering University 
Patna"""

print(clean_ocr_text(text))