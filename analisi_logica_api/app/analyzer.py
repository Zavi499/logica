"""
Italian Sentence Analyzer for Analisi Logica
Uses spaCy for NLP processing and custom rules for grammatical categorization.
"""

import spacy
from typing import List, Dict, Optional, Tuple
from .grammar_definitions import GRAMMAR_DEFINITIONS, IMPLIED_SUBJECTS, COMBINED_CATEGORIES


class AnalisiLogicaAnalyzer:
    """
    Analyzer for Italian sentences performing Analisi Logica.
    Uses spaCy Italian model for NLP and custom rules for grammar mapping.
    """

    def __init__(self, model_name: str = "it_core_news_lg"):
        """
        Initialize the analyzer with an Italian spaCy model.

        Args:
            model_name: spaCy Italian model to use (it_core_news_sm, it_core_news_md, it_core_news_lg)
        """
        try:
            self.nlp = spacy.load(model_name)
        except OSError:
            # Fallback to smaller model if large not available
            try:
                self.nlp = spacy.load("it_core_news_md")
            except OSError:
                self.nlp = spacy.load("it_core_news_sm")

        # Prepositions mapping for complement detection
        self.prep_complements = {
            # Time
            ("oggi", "ieri", "domani", "ora", "adesso", "sempre", "mai", "presto", "tardi"): "COMPLEMENTO_DI_TEMPO_DETERMINATO",

            # Preposition-based complements
            "di": "COMPLEMENTO_DI_SPECIFICAZIONE",
            "del": "COMPLEMENTO_DI_SPECIFICAZIONE",
            "della": "COMPLEMENTO_DI_SPECIFICAZIONE",
            "dello": "COMPLEMENTO_DI_SPECIFICAZIONE",
            "dei": "COMPLEMENTO_DI_SPECIFICAZIONE",
            "delle": "COMPLEMENTO_DI_SPECIFICAZIONE",
            "degli": "COMPLEMENTO_DI_SPECIFICAZIONE",

            "a": "COMPLEMENTO_DI_TERMINE",
            "al": "COMPLEMENTO_DI_MOTO_A_LUOGO",
            "alla": "COMPLEMENTO_DI_MOTO_A_LUOGO",
            "allo": "COMPLEMENTO_DI_MOTO_A_LUOGO",
            "ai": "COMPLEMENTO_DI_MOTO_A_LUOGO",
            "alle": "COMPLEMENTO_DI_MOTO_A_LUOGO",
            "agli": "COMPLEMENTO_DI_MOTO_A_LUOGO",

            "da": "COMPLEMENTO_DI_MOTO_DA_LUOGO",
            "dal": "COMPLEMENTO_DI_MOTO_DA_LUOGO",
            "dalla": "COMPLEMENTO_DI_CAUSA_EFFICIENTE",
            "dallo": "COMPLEMENTO_DI_MOTO_DA_LUOGO",
            "dai": "COMPLEMENTO_DI_MOTO_DA_LUOGO",
            "dalle": "COMPLEMENTO_DI_MOTO_DA_LUOGO",
            "dagli": "COMPLEMENTO_DI_MOTO_DA_LUOGO",

            "in": "COMPLEMENTO_DI_STATO_IN_LUOGO",
            "nel": "COMPLEMENTO_DI_STATO_IN_LUOGO",
            "nella": "COMPLEMENTO_DI_STATO_IN_LUOGO",
            "nello": "COMPLEMENTO_DI_STATO_IN_LUOGO",
            "nei": "COMPLEMENTO_DI_STATO_IN_LUOGO",
            "nelle": "COMPLEMENTO_DI_STATO_IN_LUOGO",
            "negli": "COMPLEMENTO_DI_STATO_IN_LUOGO",

            "con": "COMPLEMENTO_DI_UNIONE",
            "su": "COMPLEMENTO_DI_STATO_IN_LUOGO",
            "sul": "COMPLEMENTO_DI_STATO_IN_LUOGO",
            "sulla": "COMPLEMENTO_DI_STATO_IN_LUOGO",
            "sullo": "COMPLEMENTO_DI_STATO_IN_LUOGO",
            "sui": "COMPLEMENTO_DI_STATO_IN_LUOGO",
            "sulle": "COMPLEMENTO_DI_STATO_IN_LUOGO",
            "sugli": "COMPLEMENTO_DI_STATO_IN_LUOGO",

            "per": "COMPLEMENTO_DI_FINE",
            "tra": "COMPLEMENTO_DI_STATO_IN_LUOGO",
            "fra": "COMPLEMENTO_DI_STATO_IN_LUOGO",
            "verso": "COMPLEMENTO_DI_MOTO_A_LUOGO",
            "sopra": "COMPLEMENTO_DI_STATO_IN_LUOGO",
            "sotto": "COMPLEMENTO_DI_STATO_IN_LUOGO",
            "dentro": "COMPLEMENTO_DI_STATO_IN_LUOGO",
            "fuori": "COMPLEMENTO_DI_MOTO_DA_LUOGO",
            "presso": "COMPLEMENTO_DI_STATO_IN_LUOGO",
            "lungo": "COMPLEMENTO_DI_MOTO_PER_LUOGO",
            "attraverso": "COMPLEMENTO_DI_MOTO_PER_LUOGO",
            "durante": "COMPLEMENTO_DI_TEMPO_CONTINUATO",
            "dopo": "COMPLEMENTO_DI_TEMPO_DETERMINATO",
            "prima": "COMPLEMENTO_DI_TEMPO_DETERMINATO",
            "senza": "COMPLEMENTO_DI_MODO",
            "contro": "COMPLEMENTO_DI_SVANTAGGIO",
            "circa": "COMPLEMENTO_DI_TEMPO_DETERMINATO",
            "oltre": "COMPLEMENTO_DI_QUANTITA",
        }

        # Time adverbs
        self.time_adverbs = {
            "oggi", "ieri", "domani", "ora", "adesso", "sempre", "mai",
            "presto", "tardi", "subito", "poi", "prima", "dopo", "ancora",
            "già", "appena", "finora", "ormai", "stamattina", "stasera",
            "stanotte", "ieri", "l'altro ieri", "dopodomani"
        }

        # Manner adverbs (typically ending in -mente)
        self.manner_indicators = ["-mente", "bene", "male", "così", "piano", "forte"]

        # Copula verbs for predicato nominale
        self.copula_verbs = {"essere", "sembrare", "parere", "diventare", "restare", "rimanere"}

        # Conjunctions
        self.conjunctions = {
            "e", "ed", "o", "oppure", "ma", "però", "tuttavia", "anzi",
            "anche", "inoltre", "pure", "né", "neanche", "nemmeno",
            "neppure", "sia", "cioè", "ossia", "ovvero", "infatti",
            "quindi", "dunque", "perciò", "pertanto", "allora", "così",
            "quando", "mentre", "finché", "fino a quando", "dopo che",
            "prima che", "se", "qualora", "purché", "affinché", "perché",
            "poiché", "siccome", "giacché", "dato che", "visto che",
            "sebbene", "benché", "nonostante", "malgrado", "quantunque",
            "come", "quanto", "che", "piuttosto"
        }

    def analyze(self, text: str) -> Dict:
        """
        Perform Analisi Logica on the given Italian text.

        Args:
            text: Italian text to analyze

        Returns:
            Dictionary containing the analysis results
        """
        # Clean and process text
        text = self._clean_text(text)
        doc = self.nlp(text)

        results = {
            "original_text": text,
            "analysis": []
        }

        # Track analyzed tokens to avoid duplicates
        analyzed_indices = set()

        # First pass: identify main components
        for sent in doc.sents:
            sent_analysis = self._analyze_sentence(sent, analyzed_indices)
            results["analysis"].extend(sent_analysis)

        return results

    def _clean_text(self, text: str) -> str:
        """Clean input text for processing."""
        # Remove extra whitespace
        text = " ".join(text.split())
        # Remove problematic characters but keep punctuation
        text = text.replace('"', '').replace('"', '').replace('"', '')
        return text.strip()

    def _analyze_sentence(self, sent, analyzed_indices: set) -> List[Dict]:
        """Analyze a single sentence."""
        analysis = []
        tokens = list(sent)
        i = 0

        # Check for implied subject at sentence start
        has_explicit_subject = self._has_explicit_subject(sent)

        while i < len(tokens):
            token = tokens[i]

            if token.i in analyzed_indices:
                i += 1
                continue

            result = self._analyze_token(token, tokens, i, analyzed_indices, has_explicit_subject)

            if result:
                analysis.append(result)
                # Mark tokens as analyzed
                if "token_indices" in result:
                    analyzed_indices.update(result["token_indices"])
                    del result["token_indices"]
                else:
                    analyzed_indices.add(token.i)

            i += 1

        return analysis

    def _has_explicit_subject(self, sent) -> bool:
        """Check if sentence has an explicit subject."""
        for token in sent:
            if token.dep_ in ("nsubj", "nsubjpass"):
                return True
        return False

    def _analyze_token(self, token, tokens: List, idx: int,
                       analyzed_indices: set, has_explicit_subject: bool) -> Optional[Dict]:
        """Analyze a single token and return its grammatical role."""

        text = token.text
        lemma = token.lemma_.lower()
        pos = token.pos_
        dep = token.dep_

        # Skip punctuation
        if pos == "PUNCT":
            return None

        # Check for conjunction first
        if text.lower() in self.conjunctions or pos == "CCONJ" or pos == "SCONJ":
            return self._create_result(text, "CONGIUNZIONE")

        # Check for implied subject before verb
        if pos == "VERB" and dep == "ROOT" and not has_explicit_subject:
            # Add implied subject
            implied = self._get_implied_subject(token)
            if implied:
                # Return implied subject, verb will be analyzed in next iteration
                return self._create_result(implied, "SOGGETTO")

        # Check for subject
        if dep in ("nsubj", "nsubjpass"):
            # Check if it's a relative pronoun acting as subject
            if token.text.lower() == "che":
                return self._create_result(text, "SOGGETTO")

            # Get full subject phrase with attributes
            subject_phrase, indices = self._get_noun_phrase(token)
            return self._create_result(subject_phrase, "SOGGETTO", indices)

        # Check for predicate
        if pos == "VERB":
            return self._analyze_verb(token, tokens, idx, analyzed_indices)

        # Check for direct object
        if dep == "obj" or dep == "dobj":
            # Check for accompanying adjective
            phrase, indices, has_attr = self._get_noun_phrase_with_attr(token)
            if has_attr:
                return self._create_result(phrase, "COMPLEMENTO_OGGETTO_ATTRIBUTO", indices, combined=True)
            return self._create_result(phrase, "COMPLEMENTO_OGGETTO", indices)

        # Check for attribute (adjective modifying noun)
        if pos == "ADJ" and dep in ("amod", "advmod"):
            return self._create_result(text, "ATTRIBUTO")

        # Check for adverbs
        if pos == "ADV":
            return self._analyze_adverb(token)

        # Check for prepositions and their complements
        if pos == "ADP" or dep == "case":
            return self._analyze_preposition(token, tokens, idx, analyzed_indices)

        # Check for indirect object
        if dep == "iobj":
            phrase, indices = self._get_noun_phrase(token)
            return self._create_result(phrase, "COMPLEMENTO_DI_TERMINE", indices)

        # Check for oblique (prepositional complements)
        if dep == "obl":
            return self._analyze_oblique(token, analyzed_indices)

        return None

    def _analyze_verb(self, token, tokens: List, idx: int, analyzed_indices: set) -> Dict:
        """Analyze a verb and determine if it's predicato verbale or nominale."""

        # Get the full verb phrase
        verb_phrase = self._get_verb_phrase(token)

        # Check for copula (predicato nominale)
        if token.lemma_.lower() in self.copula_verbs:
            # Look for predicate adjective or noun
            for child in token.children:
                if child.dep_ in ("attr", "acomp", "xcomp") or child.pos_ in ("ADJ", "NOUN"):
                    # Include the complement in the predicato nominale
                    full_pred = f"{verb_phrase} {self._get_noun_phrase(child)[0]}"
                    analyzed_indices.add(child.i)
                    return self._create_result(full_pred.strip(), "PREDICATO_NOMINALE")

        return self._create_result(verb_phrase, "PREDICATO_VERBALE")

    def _analyze_adverb(self, token) -> Dict:
        """Analyze an adverb and categorize it."""
        text = token.text.lower()

        # Check for time adverbs
        if text in self.time_adverbs:
            return self._create_result(token.text, "COMPLEMENTO_DI_TEMPO_DETERMINATO")

        # Check for manner adverbs (typically ending in -mente)
        if text.endswith("mente") or text in ("bene", "male", "così", "piano", "forte"):
            return self._create_result(token.text, "COMPLEMENTO_DI_MODO")

        # Default to manner complement for other adverbs
        return self._create_result(token.text, "COMPLEMENTO_DI_MODO")

    def _analyze_preposition(self, token, tokens: List, idx: int,
                            analyzed_indices: set) -> Optional[Dict]:
        """Analyze a preposition and its governed phrase."""

        prep_text = token.text.lower()

        # Get the noun governed by this preposition
        governed = None
        for child in token.head.children:
            if child.dep_ == "obl" and child.i not in analyzed_indices:
                governed = child
                break

        if governed:
            phrase, indices = self._get_noun_phrase(governed)
            full_phrase = f"{token.text} {phrase}"
            indices.add(token.i)

            complement_type = self._get_complement_type(prep_text, governed)
            return self._create_result(full_phrase, complement_type, indices)

        return None

    def _analyze_oblique(self, token, analyzed_indices: set) -> Dict:
        """Analyze an oblique dependency (prepositional complement)."""

        # Find the preposition
        prep = None
        for child in token.children:
            if child.dep_ == "case":
                prep = child
                break

        # Get the full phrase
        phrase, indices = self._get_noun_phrase(token)

        if prep:
            full_phrase = f"{prep.text} {phrase}"
            indices.add(prep.i)
            complement_type = self._get_complement_type(prep.text.lower(), token)
        else:
            full_phrase = phrase
            complement_type = "COMPLEMENTO_DI_SPECIFICAZIONE"  # Default

        # Check for accompanying adjective (attributo)
        has_attr = any(child.pos_ == "ADJ" for child in token.children if child.dep_ == "amod")
        if has_attr:
            return self._create_result(full_phrase, "COMPLEMENTO_SPECIFICAZIONE_ATTRIBUTO",
                                      indices, combined=True)

        return self._create_result(full_phrase, complement_type, indices)

    def _get_complement_type(self, prep: str, governed_token) -> str:
        """Determine the complement type based on preposition and context."""

        prep_lower = prep.lower()

        # Direct mapping
        if prep_lower in self.prep_complements:
            base_type = self.prep_complements[prep_lower]

            # Context-based refinement
            if prep_lower in ("con",):
                # Check if it's with a person (compagnia) or thing (unione)
                if governed_token.pos_ == "PROPN" or self._is_person(governed_token):
                    return "COMPLEMENTO_DI_COMPAGNIA"
                return "COMPLEMENTO_DI_UNIONE"

            if prep_lower in ("a", "al", "alla", "allo", "ai", "alle", "agli"):
                # Check if it's dative (termine) or locative (moto a luogo)
                if governed_token.head.pos_ == "VERB":
                    verb_lemma = governed_token.head.lemma_.lower()
                    if verb_lemma in ("dare", "dire", "parlare", "chiedere", "rispondere",
                                     "scrivere", "telefonare", "mandare", "inviare"):
                        return "COMPLEMENTO_DI_TERMINE"
                return base_type

            if prep_lower in ("per",):
                # Could be fine/scopo, moto per luogo, or tempo continuato
                if any(child.text.lower() in ("ore", "minuti", "giorni", "anni", "mesi")
                       for child in governed_token.subtree):
                    return "COMPLEMENTO_DI_TEMPO_CONTINUATO"
                return "COMPLEMENTO_DI_FINE"

            return base_type

        return "COMPLEMENTO_DI_SPECIFICAZIONE"  # Default

    def _get_implied_subject(self, verb_token) -> Optional[str]:
        """Get implied subject based on verb conjugation."""

        morph = verb_token.morph
        person = morph.get("Person")
        number = morph.get("Number")

        if person and number:
            person_val = person[0] if person else "3"
            number_val = "s" if number and number[0] == "Sing" else "p"
            key = f"{person_val}{number_val}"
            return IMPLIED_SUBJECTS.get(key)

        return None

    def _get_verb_phrase(self, token) -> str:
        """Get the full verb phrase including auxiliaries."""

        parts = []

        # Get auxiliaries
        for child in token.children:
            if child.dep_ == "aux" or child.dep_ == "auxpass":
                parts.append(child.text)

        parts.append(token.text)

        # Get verb particles
        for child in token.children:
            if child.dep_ == "compound:prt":
                parts.append(child.text)

        return " ".join(parts)

    def _get_noun_phrase(self, token) -> Tuple[str, set]:
        """Get the full noun phrase with determiners and modifiers."""

        indices = {token.i}
        parts = []

        # Collect all tokens in the subtree
        subtree_tokens = sorted(token.subtree, key=lambda t: t.i)

        for t in subtree_tokens:
            if t.dep_ not in ("punct", "case"):  # Exclude punctuation and prepositions
                parts.append(t.text)
                indices.add(t.i)

        return " ".join(parts), indices

    def _get_noun_phrase_with_attr(self, token) -> Tuple[str, set, bool]:
        """Get noun phrase and check if it has an attribute (adjective)."""

        phrase, indices = self._get_noun_phrase(token)
        has_attr = any(child.pos_ == "ADJ" and child.dep_ == "amod"
                      for child in token.children)

        return phrase, indices, has_attr

    def _is_person(self, token) -> bool:
        """Check if a token refers to a person."""

        # Check entity type
        if token.ent_type_ in ("PER", "PERSON"):
            return True

        # Check for common person nouns
        person_nouns = {"persona", "uomo", "donna", "ragazzo", "ragazza",
                       "bambino", "bambina", "signore", "signora", "amico", "amica"}

        return token.lemma_.lower() in person_nouns

    def _create_result(self, text: str, category_key: str,
                       indices: set = None, combined: bool = False) -> Dict:
        """Create a result dictionary for an analyzed element."""

        if combined and category_key in COMBINED_CATEGORIES:
            definition = COMBINED_CATEGORIES[category_key]
        elif category_key in GRAMMAR_DEFINITIONS:
            definition = GRAMMAR_DEFINITIONS[category_key]
        else:
            # Fallback
            definition = {
                "name": category_key.replace("_", " "),
                "description": ""
            }

        result = {
            "text": text,
            "category": definition["name"],
            "description": definition["description"]
        }

        if indices:
            result["token_indices"] = indices

        return result


# Singleton instance for reuse
_analyzer_instance = None


def get_analyzer() -> AnalisiLogicaAnalyzer:
    """Get or create the analyzer instance."""
    global _analyzer_instance
    if _analyzer_instance is None:
        _analyzer_instance = AnalisiLogicaAnalyzer()
    return _analyzer_instance
