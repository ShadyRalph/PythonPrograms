def abecedarian(seq):
    if len(seq)==1:
            return True
    if seq[0]>seq[1]:
            return False
    return abecedarian(seq[1:])
        
print('Is "accddmop" a abecedarian?',abecedarian("accddmop"))
print('Is "accddmop" a abecedarian?',abecedarian("addccnm"))
    
