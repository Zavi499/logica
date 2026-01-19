"""
Italian Grammar Definitions for Analisi Logica
Contains all grammatical categories and their descriptions in Italian.
"""

# Grammar category definitions with Italian descriptions
GRAMMAR_DEFINITIONS = {
    # Subject
    "SOGGETTO": {
        "name": "SOGGETTO",
        "description": "indica la persona, animale o cosa che compie o subisce l'azione espressa dal predicato; per individuarlo occorre partire dal verbo e porsi la domanda chi?/che cosa? e farla seguire dal verbo della frase coniugato alla terza persona singolare (es: tu corri nel prato-->chi corre nel prato?-->tu)."
    },

    # Predicates
    "PREDICATO_VERBALE": {
        "name": "PREDICATO VERBALE",
        "description": "indica l'azione compiuta o subita dal soggetto, oppure un fenomeno che accade sul soggetto, oppure una condizione in cui si trova il soggetto."
    },
    "PREDICATO_NOMINALE": {
        "name": "PREDICATO NOMINALE",
        "description": "indica un modo di essere del soggetto ed è formato dal verbo essere seguito da un nome o da un aggettivo."
    },

    # Direct and Indirect Objects
    "COMPLEMENTO_OGGETTO": {
        "name": "COMPLEMENTO OGGETTO",
        "description": "indica la persona, l'animale o la cosa su cui cade direttamente l'azione compiuta dal soggetto ed espressa da un verbo transitivo alla forma attiva o riflessiva."
    },
    "COMPLEMENTO_DI_TERMINE": {
        "name": "COMPLEMENTO DI TERMINE",
        "description": "indica la persona, l'animale o la cosa a cui è rivolta l'azione espressa dal predicato verbale. Risponde alle domande: a chi? a che cosa?"
    },

    # Time Complements
    "COMPLEMENTO_DI_TEMPO_DETERMINATO": {
        "name": "COMPLEMENTO DI TEMPO DETERMINATO",
        "description": "indica il momento o l'epoca in cui si attua l'azione espressa dal predicato verbale."
    },
    "COMPLEMENTO_DI_TEMPO_CONTINUATO": {
        "name": "COMPLEMENTO DI TEMPO CONTINUATO",
        "description": "indica la durata dell'azione espressa dal predicato verbale. Risponde alle domande: per quanto tempo? da quanto tempo?"
    },

    # Place Complements
    "COMPLEMENTO_DI_STATO_IN_LUOGO": {
        "name": "COMPLEMENTO DI STATO IN LUOGO",
        "description": "indica dove avviene l'azione, dove si trova qualcuno o qualcosa, oppure dove si verifica una certa situazione."
    },
    "COMPLEMENTO_DI_MOTO_A_LUOGO": {
        "name": "COMPLEMENTO DI MOTO A LUOGO",
        "description": "indica il luogo verso cui si dirige qualcuno o qualcosa, oppure il luogo in cui si entra."
    },
    "COMPLEMENTO_DI_MOTO_DA_LUOGO": {
        "name": "COMPLEMENTO DI MOTO DA LUOGO",
        "description": "indica il luogo da cui proviene o si allontana qualcuno o qualcosa."
    },
    "COMPLEMENTO_DI_MOTO_PER_LUOGO": {
        "name": "COMPLEMENTO DI MOTO PER LUOGO",
        "description": "indica il luogo attraverso cui passa qualcuno o qualcosa."
    },

    # Specification and Partitive
    "COMPLEMENTO_DI_SPECIFICAZIONE": {
        "name": "COMPLEMENTO DI SPECIFICAZIONE",
        "description": "precisa il significato del termine a cui si riferisce, che altrimenti resterebbe generico."
    },
    "COMPLEMENTO_PARTITIVO": {
        "name": "COMPLEMENTO PARTITIVO",
        "description": "indica il tutto di cui si considera solo una parte."
    },

    # Agent and Cause
    "COMPLEMENTO_DI_AGENTE": {
        "name": "COMPLEMENTO DI AGENTE",
        "description": "indica la persona o l'essere animato da cui è compiuta l'azione espressa dal verbo di forma passiva."
    },
    "COMPLEMENTO_DI_CAUSA_EFFICIENTE": {
        "name": "COMPLEMENTO DI CAUSA EFFICIENTE",
        "description": "indica la cosa da cui è compiuta l'azione espressa dal verbo di forma passiva."
    },
    "COMPLEMENTO_DI_CAUSA": {
        "name": "COMPLEMENTO DI CAUSA",
        "description": "indica il motivo o la ragione per cui si verifica l'azione o la situazione espressa dal predicato."
    },

    # Manner and Means
    "COMPLEMENTO_DI_MODO": {
        "name": "COMPLEMENTO DI MODO O MANIERA",
        "description": "indica il modo in cui si svolge l'azione espressa dal predicato verbale, oppure la maniera in cui qualcuno o qualcosa si presenta."
    },
    "COMPLEMENTO_DI_MEZZO": {
        "name": "COMPLEMENTO DI MEZZO O STRUMENTO",
        "description": "indica la persona, l'animale o la cosa per mezzo della quale si compie l'azione espressa dal predicato."
    },

    # Company and Union
    "COMPLEMENTO_DI_COMPAGNIA": {
        "name": "COMPLEMENTO DI COMPAGNIA",
        "description": "indica la persona o l'essere animato insieme al quale si compie l'azione o ci si trova in una determinata situazione."
    },
    "COMPLEMENTO_DI_UNIONE": {
        "name": "COMPLEMENTO DI UNIONE",
        "description": "indica la cosa che viene presa (o raccolta, collegata..) assieme ad un altro oggetto."
    },

    # Purpose and Advantage
    "COMPLEMENTO_DI_FINE": {
        "name": "COMPLEMENTO DI FINE O SCOPO",
        "description": "indica il fine, lo scopo per cui si compie l'azione espressa dal predicato."
    },
    "COMPLEMENTO_DI_VANTAGGIO": {
        "name": "COMPLEMENTO DI VANTAGGIO",
        "description": "indica la persona, l'animale o la cosa a vantaggio della quale si compie l'azione."
    },
    "COMPLEMENTO_DI_SVANTAGGIO": {
        "name": "COMPLEMENTO DI SVANTAGGIO",
        "description": "indica la persona, l'animale o la cosa a svantaggio della quale si compie l'azione."
    },

    # Quality and Material
    "COMPLEMENTO_DI_QUALITA": {
        "name": "COMPLEMENTO DI QUALITÀ",
        "description": "indica una qualità fisica o morale di una persona, animale o cosa."
    },
    "COMPLEMENTO_DI_MATERIA": {
        "name": "COMPLEMENTO DI MATERIA",
        "description": "indica la materia di cui è fatto un oggetto."
    },

    # Argument and Topic
    "COMPLEMENTO_DI_ARGOMENTO": {
        "name": "COMPLEMENTO DI ARGOMENTO",
        "description": "indica l'argomento di cui si parla o si scrive."
    },

    # Comparison
    "COMPLEMENTO_DI_PARAGONE": {
        "name": "COMPLEMENTO DI PARAGONE",
        "description": "indica il secondo termine di paragone in un confronto."
    },

    # Age
    "COMPLEMENTO_DI_ETA": {
        "name": "COMPLEMENTO DI ETÀ",
        "description": "indica l'età di una persona, animale o cosa."
    },

    # Quantity and Measure
    "COMPLEMENTO_DI_QUANTITA": {
        "name": "COMPLEMENTO DI QUANTITÀ O MISURA",
        "description": "indica la misura, il peso, il prezzo, la distanza, l'estensione di qualcuno o qualcosa."
    },

    # Limitation
    "COMPLEMENTO_DI_LIMITAZIONE": {
        "name": "COMPLEMENTO DI LIMITAZIONE",
        "description": "indica entro quali limiti vale ciò che si dice nella proposizione."
    },

    # Origin
    "COMPLEMENTO_DI_ORIGINE": {
        "name": "COMPLEMENTO DI ORIGINE O PROVENIENZA",
        "description": "indica l'origine, la provenienza, la discendenza di qualcuno o qualcosa."
    },

    # Separation
    "COMPLEMENTO_DI_ALLONTANAMENTO": {
        "name": "COMPLEMENTO DI ALLONTANAMENTO O SEPARAZIONE",
        "description": "indica la persona, l'animale o la cosa da cui ci si allontana o separa."
    },

    # Attribute and Apposition
    "ATTRIBUTO": {
        "name": "ATTRIBUTO",
        "description": "è un aggettivo o un participio che concorda in genere, numero e funzione sintattica con il nome a cui si riferisce."
    },
    "APPOSIZIONE": {
        "name": "APPOSIZIONE",
        "description": "è un nome che si aggiunge a un altro nome per meglio determinarlo o qualificarlo."
    },

    # Conjunction
    "CONGIUNZIONE": {
        "name": "CONGIUNZIONE",
        "description": "parte invariabile del discorso utilizzata per collegare tra loro due elementi all'interno di una proposizione, oppure due o più proposizioni all'interno di un periodo."
    },

    # Vocative
    "VOCATIVO": {
        "name": "VOCATIVO",
        "description": "indica la persona, l'animale o la cosa personificata a cui ci si rivolge."
    },

    # Exclamation
    "ESCLAMAZIONE": {
        "name": "ESCLAMAZIONE O INTERIEZIONE",
        "description": "esprime un sentimento improvviso dell'animo (gioia, dolore, meraviglia, ecc.)."
    },
}

# Implied subjects based on verb conjugation
IMPLIED_SUBJECTS = {
    "1s": "io (soggetto sottinteso)",
    "2s": "tu (soggetto sottinteso)",
    "3s": "egli/ella (soggetto sottinteso)",
    "1p": "noi (soggetto sottinteso)",
    "2p": "voi (soggetto sottinteso)",
    "3p": "essi/esse (soggetto sottinteso)",
}

# Combined categories
COMBINED_CATEGORIES = {
    "COMPLEMENTO_OGGETTO_ATTRIBUTO": {
        "name": "COMPLEMENTO OGGETTO+ATTRIBUTO",
        "description": "il complemento oggetto indica la persona, l'animale o la cosa su cui cade direttamente l'azione compiuta dal soggetto ed espressa da un verbo transitivo alla forma attiva o riflessiva. L'attributo è un aggettivo riferito al complemento oggetto."
    },
    "COMPLEMENTO_SPECIFICAZIONE_ATTRIBUTO": {
        "name": "COMPLEMENTO DI SPECIFICAZIONE+ATTRIBUTO",
        "description": "precisa il significato del termine a cui si riferisce, che altrimenti resterebbe generico."
    },
}
