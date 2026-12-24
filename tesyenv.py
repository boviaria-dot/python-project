import os 
from dotenv import load_dotenv 

load_dotenv()

show_test = load_dotenv (override=True)
pos_pass =os.environ['POS_PASS']

print (show_test) 
print (pos_pass
       )