import os
from dotenv import load_dotenv

load_dotenv()

OPENAI_API_KEY=os.environ["OPENAI_API_KEY"]
# Defining main function
def main():
    print("hey there")


# Using the special variable 
# __name__
if __name__=="__main__":
    main()