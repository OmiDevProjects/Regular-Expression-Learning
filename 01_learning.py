import re

with open('data.txt', 'r', encoding="utf-8") as fp:
    raw_text = fp.read()

text_to_search = '''
abcdefghijklmnopqurtuvwxyz
ABCDEFGHIJKLMNOPQRSTUVWXYZ
1234567890

Ha HaHa

MetaCharacters (Need to be escaped):
. ^ $ * + ? { } [ ] \ | ( )

coreyms.com

321-555-4321
123.555.1234
123*555*1234
800-555-1234
900-555-1234

Mr. Schafer
Mr Smith
Ms Davis
Mrs. Robinson
Mr. T
'''

sentence = 'Start a sentence and then bring it to an end'

# pattern = re.compile(r'start', re.I)
pattern = re.compile('coreyms\.com')

# For Numbers Only
pattern = re.compile('\d')

# For Other than numbers :: Not a Digit
pattern = re.compile('\D')

# Word character
pattern = re.compile('\w')

# Not a word character
pattern = re.compile('\W')

# White spaces
pattern = re.compile('\s')

# Not whitespaces
pattern = re.compile('\S')

# Word boundary
pattern = re.compile(r'\bHa')

# Not a word boundary
pattern = re.compile(r'\BHa')

# begining of the string
pattern = re.compile(r'^Start')

# End of the string
pattern = re.compile(r'end$')

# Phone number matching
pattern = re.compile(r'\d\d\d.\d\d\d.\d\d\d\d')

# Want specific characters only
pattern = re.compile(r'\d\d\d[-.]\d\d\d[-.]\d\d\d\d')

# pattern = re.compile(r'')


# Find text from the para
matches = pattern.finditer(text_to_search)

for match in matches:
    print(match)


