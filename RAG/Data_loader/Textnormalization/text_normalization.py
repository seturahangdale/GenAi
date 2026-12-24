import re
class Textnormalization:
    def __init__(self, text):
        if type(text)==str:
            self.text = text
        else:
            print("Please provide a valid string input.")
            exit()

    def remove_html_tags(self):
    
        self.text = re.sub(r'</?[a-zA-Z0-9]+>', '', self.text)  # Remove HTML tags

    def remove_url(self):
        self.text = re.sub(r'https?://www/.[a-zA-Z0-9]+/.[a-zA-Z0-9]{2,}',"",self.text)
    def lower_case(self):
        self.text =self.text.lower().strip()
        return(self.text)
    def contractions (self):
        import contractions
        self.text = contractions.fix(self.text)
    def handling_emojis(self):
        import emoji
        try:
            option =int(input(
            """
                select option 
                replace emoji option 1
                text emoji option2
                """))
            if option ==1:
                self.text=emoji.repalce_emoji(self.text)
            elif option==2:
                self.text=emoji.demojize(self.text)
            else:
                raise ValueError("invalid input")
        except Exception as e:
            print(e)
    def correct_spelling(self):
        from textblob import TextBlob
        self.text= str(TextBlob(self.text).correct())
    def remove_duplicates(self):
        
        data=[]
        for sentence in self.text.split('.'):
            if sentence not in data:
                data.append(sentence)
        self.text= '.'.join(data)
    def remove_punctuation(self):
        import string
        punc=string.punctuation
        self.text = re.sub(f'[{punc}]','',self.text)
    def remove_whitespace(self):
        self.text = re.sub(r'\s+', ' ', self.text)
    def tokenize(self):
        import nltk
        from nltk import word_tokenize,sent_tokenize
        choice = int(input("""
         Enter 1 for word tokenization 
         2 for sentence tokenization: 
         """))
        try:
            if choice == 1:
                self.text = word_tokenize(self.text)
            elif choice == 2:
                self.text = sent_tokenize(self.text)
            else:
                raise ValueError("Invalid choice.")
        except Exception as e:
            print(e)
        from nltk.stem import SnowballStemmer
        try: 
            option=int('''1)Stemming\n2)Lemmetization''')
            if option ==1:
                stemmer = SnowballStemmer('english')
                self.data=''.join(
                    [stemmer.stem(token)for token in self.data.split()]
                ) 
                
            elif option ==2 :
                nlp = spacy.load('en_core_web_sm')
                tokens = nlp(self.data)           
                tokens =[tokens.lemma_for token in tokens]
                self.data =''.join(tokens)
            else:
                raise ValueError('invalid option')  
        except Exception as e:
            print(f'Error:{e}')      