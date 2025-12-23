class Reverse:
    def __init__(self, s=""):
        """Constructor with optional string argument"""
        self.original_string = s
        self.reversed_string = ""
    
    def reverse_words(self):
        """Method to reverse the string word by word"""
        if not self.original_string:
            return ""
        

        words = self.original_string.split()
        

        self.reversed_string = " ".join(reversed(words))
        return self.reversed_string
    
    def display_result(self):
        """Method to display the original and reversed strings"""
        print(f"Original string: '{self.original_string}'")
        print(f"Reversed words: '{self.reversed_string}'")
        print("-" * 40)



def main():
    print("String Word Reverser")
    print("=" * 40)
    

    user_input = input("Enter a string to reverse word by word: ")
    

    rev_obj = Reverse(user_input)
    

    result = rev_obj.reverse_words()
    

    rev_obj.display_result()
    

    print(f"Result: {result}")
    

    print("\n" + "=" * 40)
    print("Example with default empty string:")
    rev_default = Reverse() 
    rev_default.reverse_words()
    rev_default.display_result()

    print("\n" + "=" * 40)
    print("Additional examples:")
    
    examples = [
        "Hello World Python",
        "The quick brown fox",
        "Python programming is fun",
        "a b c d e"
    ]
    
    for example in examples:
        rev_example = Reverse(example)
        rev_example.reverse_words()
        rev_example.display_result()



class ReverseConcise:
    def __init__(self, s=""):
        """Constructor with optional string argument"""
        self.s = s
    
    def reverse_words(self):
        """Reverse the string word by word and return result"""
        if not self.s:
            return ""
        return " ".join(self.s.split()[::-1])



def demonstrate_concise():
    print("\n" + "=" * 40)
    print("Concise Version Demonstration:")
    print("=" * 40)
    

    user_string = input("Enter another string to reverse: ")
    

    rev = ReverseConcise(user_string)
    result = rev.reverse_words()
    
    print(f"Original: '{user_string}'")
    print(f"Reversed: '{result}'")



if __name__ == "__main__":
    main()
    demonstrate_concise()