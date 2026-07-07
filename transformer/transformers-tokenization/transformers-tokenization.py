import numpy as np
from typing import List, Dict
import string

translator = str.maketrans('', '', string.punctuation)



class SimpleTokenizer:
    """
    A word-level tokenizer with special tokens.
    """
    
    def __init__(self):
        self.word_to_id: Dict[str, int] = {}
        self.id_to_word: Dict[int, str] = {}
        self.vocab_size = 0
        
        # Special tokens
        self.pad_token = "<PAD>"
        self.unk_token = "<UNK>"
        self.bos_token = "<BOS>"
        self.eos_token = "<EOS>"
    
    def build_vocab(self, texts: List[str]) -> None:
        """
        Build vocabulary from a list of texts.
        Add special tokens first, then unique words.
        """
        vocab = [self.pad_token, self.unk_token, self.bos_token, self.eos_token]

        corp_words = []



        for text in texts:
            clean_text = text.lower().translate(translator)
            words = clean_text.split(" ")
            corp_words = corp_words + words

        corp_words_unq = sorted(list(set(corp_words)))

        vocab = vocab + corp_words_unq
        self.vocab_size = len(vocab)

        self.word_to_id = {val:i for i, val in enumerate(vocab)}
        
        self.id_to_word = {i:val for i, val in enumerate(vocab)}
    
    def encode(self, text: str) -> List[int]:
        """
        Convert text to list of token IDs.
        Use UNK for unknown words.
        """
        clean_text = text.lower().translate(translator)
        words = clean_text.split(" ")

        print(words)

            
        if len(clean_text)<1 or len(words)<1:
            return []
            
        return [self.word_to_id.get(w, 1) for w in words]
        
    
    def decode(self, ids: List[int]) -> str:
        """
        Convert list of token IDs back to text.
        """
        words = [self.id_to_word.get(id, self.unk_token) for id in ids]
        print(words)
        text = ' '.join(words)
        # YOUR CODE HERE
        return text




if __name__=='__main__':
    print('yes')