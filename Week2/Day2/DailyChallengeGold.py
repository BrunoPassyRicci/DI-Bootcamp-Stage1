MATRIX_STR = '''
7ir
Tsi
h%x
i ?
sM# 
$a 
#t%'''

# Step 1: Transforming the String into a 2D List
linhas = [linha for linha in MATRIX_STR.split('\n') if linha != '']
matrix = [list(linha) for linha in linhas]

# Step 2: Processing Columns
num_colunas = min(len(linha) for linha in matrix)

# Step 3: Filtering Alpha Characters and Step 4: Replacing Symbols with Spaces
decoded_message = ""
bandeira_simbolo = False

for col in range(num_colunas):
    for linha in matrix:
        caractere = linha[col]
        if caractere.isalpha():
            if bandeira_simbolo and decoded_message != "":
                decoded_message += " "
            decoded_message += caractere
            bandeira_simbolo = False
        else:
            bandeira_simbolo = True

# Step 5: Constructing the Secret Message
print(decoded_message)
