from pistas import obter_pistas


#Teste 1: acertar no segredo
assert obter_pistas("248", "248") == "Acertaste!"

#Teste 2: um Fermi e um Pico
assert obter_pistas("843", "248") == "Fermi Pico"

#Teste 3: nenhum algarismo correto
assert obter_pistas("159", "248") == "Bagels"

#Teste 4: três Picos
assert obter_pistas("482", "248") == "Pico Pico Pico"

#Teste 5: dois Fermis
assert obter_pistas("208", "248") == "Fermi Fermi"

#Teste 6: um Fermi e dois Picos
assert obter_pistas("428", "248") == "Fermi Pico Pico"


print("Todos os testes passaram!")