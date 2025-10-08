import re

dna = input("Input DNA: ").upper()

mrna = ""

amino_acids = ""

is_building = False

ptr = 0

while re.search(r"[^ACGT]", dna):
    print(f"Invalid input: {dna} contains invalid characters.")
    
    dna = input("Input DNA: ").upper()

for i in dna:
    match i:
        case "A":
            mrna += "U"
        case "T":
            mrna += "A"
        case "C":
            mrna += "G"
        case "G":
            mrna += "C"

while ptr + 3 <= len(mrna):
    if mrna[ptr:ptr + 3] == "AUG" and not is_building:
        amino_acids += "<"
        
        is_building = True
    
    if is_building:
        match mrna[ptr:ptr + 3]:
            case "AAA":
                amino_acids += "Lys "
            case "AAU":
                amino_acids += "Asn "
            case "AAC":
                amino_acids += "Asn "
            case "AAG":
                amino_acids += "Lys "
            case "AUA":
                amino_acids += "Ile "
            case "AUU":
                amino_acids += "Ile "
            case "AUC":
                amino_acids += "Ile "
            case "AUG":
                amino_acids += "Met "
            case "ACA":
                amino_acids += "Thr "
            case "ACU":
                amino_acids += "Thr "
            case "ACC":
                amino_acids += "Thr "
            case "ACG":
                amino_acids += "Thr "
            case "AGA":
                amino_acids += "Arg "
            case "AGU":
                amino_acids += "Ser "
            case "AGC":
                amino_acids += "Ser "
            case "AGG":
                amino_acids += "Arg "
            case "UAA":
                amino_acids = amino_acids[:-1] + "> "
                
                is_building = False
            case "UAU":
                amino_acids += "Tyr "
            case "UAC":
                amino_acids += "Tyr "
            case "UAG":
                amino_acids = amino_acids[:-1] + "> "
                
                is_building = False
            case "UUA":
                amino_acids += "Leu "
            case "UUU":
                amino_acids += "Phe "
            case "UUC":
                amino_acids += "Phe "
            case "UUG":
                amino_acids += "Leu "
            case "UCA":
                amino_acids += "Ser "
            case "UCU":
                amino_acids += "Ser "
            case "UCC":
                amino_acids += "Ser "
            case "UCG":
                amino_acids += "Ser "
            case "UGA":
                amino_acids = amino_acids[:-1] + "> "
                
                is_building = False
            case "UGU":
                amino_acids += "Cys "
            case "UGC":
                amino_acids += "Cys "
            case "UGG":
                amino_acids += "Trp "
            case "CAA":
                amino_acids += "Gln "
            case "CAU":
                amino_acids += "His "
            case "CAC":
                amino_acids += "His "
            case "CAG":
                amino_acids += "Gln "
            case "CUA":
                amino_acids += "Leu "
            case "CUU":
                amino_acids += "Leu "
            case "CUC":
                amino_acids += "Leu "
            case "CUG":
                amino_acids += "Leu "
            case "CCA":
                amino_acids += "Pro "
            case "CCU":
                amino_acids += "Pro "
            case "CCC":
                amino_acids += "Pro "
            case "CCG":
                amino_acids += "Pro "
            case "CGA":
                amino_acids += "Arg "
            case "CGU":
                amino_acids += "Arg "
            case "CGC":
                amino_acids += "Arg "
            case "CGG":
                amino_acids += "Arg "
            case "GAA":
                amino_acids += "Glu "
            case "GAU":
                amino_acids += "Asp "
            case "GAC":
                amino_acids += "Asp "
            case "GAG":
                amino_acids += "Glu "
            case "GUA":
                amino_acids += "Val "
            case "GUU":
                amino_acids += "Val "
            case "GUC":
                amino_acids += "Val "
            case "GUG":
                amino_acids += "Val "
            case "GCA":
                amino_acids += "Ala "
            case "GCU":
                amino_acids += "Ala "
            case "GCC":
                amino_acids += "Ala "
            case "GCG":
                amino_acids += "Ala "
            case "GGA":
                amino_acids += "Gly "
            case "GGU":
                amino_acids += "Gly "
            case "GGC":
                amino_acids += "Gly "
            case "GGG":
                amino_acids += "Gly "
    
    ptr += 3

amino_acids = amino_acids[:-1]

if is_building:
    amino_acids += ">"

print(f"DNA: {dna}")
print(f"mRNA: {mrna}")
print(f"Amino acids: {amino_acids}")