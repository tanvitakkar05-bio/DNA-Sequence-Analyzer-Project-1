def get_input():
    a = input("Enter the DNA sequence:")
    return a


def clean_sequence(a):
    b = a.strip().replace(" ", "").upper()
    return b


def validate_sequence(b):
    if not b:
        print("The DNA sequence cannot be empty.")
        exit()
    else:
        valid = True
        for i in b:
            if i not in "ATGC":
                valid = False
                break
    if valid:
        print("The given DNA sequence is valid.")
        return True
    else:
        print("Sorry, the DNA sequence entered is invalid.")
    exit()


def calculate_length(b):
    c = len(b)
    print("Number of Nucleotides:", c)
    return c


def count_nucleotide(b):
    d = b.count("A")
    e = b.count("T")
    f = b.count("G")
    g = b.count("C")
    Nucleotides = {
        "Adenosine present": d,
        "Thymine present": e,
        "Guanine present": f,
        "Cytosine present": g,
    }
    print("Nucleotides are as follows:", Nucleotides)
    return d, e, f, g


def calculate_gc_at(c, d, e, f, g):
    h = ((f + g) / c) * 100
    j = ((d + e) / c) * 100
    print("The GC content present in the DNA sequence is:", h, "%")
    print("The AT content present in the DNA sequence is:", j, "%")
    return h, j


def complementary_strand(b):
    print("The DNA strand:", b)
    k = ""
    for i in b:
        if i == "A":
            k = k + "T"
        elif i == "T":
            k = k + "A"
        elif i == "G":
            k = k + "C"
        elif i == "C":
            k = k + "G"
    print("The complementary strand (template strand) with polarity 3'-5' is:", k)
    print("The coding strand is (5'-3'):", b)
    return k


def revere_complementarystrand(k):
    l = k[::-1]
    print("The reverse complementary strand with polarity 5'-3' is:", l)
    return l


def transcribe_seqence(b):
    m = b.replace("T", "U")
    print("mRNA:", m)
    return m


def form_codon(m):
    cod = []
    start = m.find("AUG")
    rem = (len(m) - start) % 3
    if rem == 0:
        if start != -1:
            for i in range(m.index("AUG"), len(m), 3):
                cod.append(m[i : i + 3])
        else:
             print("No start codon identified.")
    if rem != 0:
        if start != -1:
            for i in range(m.index("AUG"), (len(m) - rem), 3):
                cod.append(m[i : i + 3])
        else:
             print("No start codon identified.")
    print("Codons formed are:", cod)
    return cod


def utrs_identified(m):
    start = m.find("AUG")
    rem = (len(m) - start) % 3
    utr = ""
    utb = ""
    if start > 0:
        utr = m[:start]
        print("5' untranslated regions are:", utr)

    if rem != 0 and start != -1:
        utb = m[-rem:]
        print("3' untranslated trailing base are:", utb)
    return utr, utb


def identify_start_stop_codon(cod):
    start_codon = []
    stop_codons = []
    for i in cod:
        if i == "AUG":
            start_codon.append(i)
            print("start codon is:", i)
        elif i in ("UAA", "UAG", "UGA"):
            stop_codons.append(i)
            print("Stop codons are:", i)
    return start_codon, stop_codons


def translate_protein(cod):
    cod_dict = {
        "UUU": "Phe",
        "UUC": "Phe",
        "UUA": "Leu",
        "UUG": "Leu",
        "UCU": "Ser",
        "UCC": "Ser",
        "UCA": "Ser",
        "UCG": "Ser",
        "UAU": "Tyr",
        "UAC": "Tyr",
        "UAA": "*",
        "UAG": "*",
        "UGU": "Cys",
        "UGC": "Cys",
        "UGA": "*",
        "UGG": "Trp",
        "CUU": "Leu",
        "CUC": "Leu",
        "CUA": "Leu",
        "CUG": "Leu",
        "CCU": "Pro",
        "CCC": "Pro",
        "CCA": "Pro",
        "CCG": "Pro",
        "CAU": "His",
        "CAC": "His",
        "CAA": "Gln",
        "CAG": "Gln",
        "CGU": "Arg",
        "CGC": "Arg",
        "CGA": "Arg",
        "CGG": "Arg",
        "AUU": "Ile",
        "AUC": "Ile",
        "AUA": "Ile",
        "AUG": "Met",
        "ACU": "Thr",
        "ACC": "Thr",
        "ACA": "Thr",
        "ACG": "Thr",
        "AAU": "Asn",
        "AAC": "Asn",
        "AAA": "Lys",
        "AAG": "Lys",
        "AGU": "Ser",
        "AGC": "Ser",
        "AGA": "Arg",
        "AGG": "Arg",
        "GUU": "Val",
        "GUC": "Val",
        "GUA": "Val",
        "GUG": "Val",
        "GCU": "Ala",
        "GCC": "Ala",
        "GCA": "Ala",
        "GCG": "Ala",
        "GAU": "Asp",
        "GAC": "Asp",
        "GAA": "Glu",
        "GAG": "Glu",
        "GGU": "Gly",
        "GGC": "Gly",
        "GGA": "Gly",
        "GGG": "Gly",
    }
    protein = []
    for i in cod:
        if i == "AUG":
            protein.append(cod_dict[i])
            for j in range(cod.index("AUG") + 1, len(cod)):
                if cod[j] in ("UAA", "UAG", "UGA"):
                    break
                else:
                    protein.append(cod_dict[cod[j]])
            break
    print("the protein sequence read is:", protein)
    return protein


a = get_input()
b = clean_sequence(a)
validate_status = validate_sequence(b)
c = calculate_length(b)
d, e, f, g = count_nucleotide(b)
h, j = calculate_gc_at(c, d, e, f, g)
k = complementary_strand(b)
l = revere_complementarystrand(k)
m = transcribe_seqence(b)
cod = form_codon(m)
utr, utb = utrs_identified(m)
start_codon, stop_codons = identify_start_stop_codon(cod)
protein = translate_protein(cod)


def generate_report():
    print("DNA ANALYSIS REPORT:")

    print("Original DNA sequence:", a)
    print("Cleaned DNA sequence:", b)
    print("Validation Status:", validate_status)

    print("DNA sequence information:")
    print("Total Number of Nucleotides:", c)
    print("Adenine present:", d)
    print("Thymine present:", e)
    print("Guanine present:", f)
    print("Cytosine present:", g)
    print("Total Purines (A+G):", d + f)
    print("Total Pyrimidines (T+C):", e + g)
    print("Total GC content:", h)
    print("Total AT content:", j)
    print("DNA Complementary strand:", k)
    print("Reverse Complementary strand:", l)
    print("Transcription-(mRNA sequence):", m)
    print("Codon Information-(Codons formed):", cod)
    print("5' UTR:", utr)
    print("3' untanslated trailing bases:", utb)
    print("Codon Information-(Start codon):", start_codon)
    print("Codon Information-(Stop codon identified):", stop_codons)
    print("Translation-(Protein sequence:)", protein)


generate_report()
