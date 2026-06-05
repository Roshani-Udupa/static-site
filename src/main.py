from textnode import TextNode, TextType
def main():
    tn = TextNode("hello world", TextType.TEXT, "http://example.com")
    print(tn)

if __name__ == "__main__":
    main()