with open("input.txt", "r") as input_file:
    content = input_file.read()
    words=content.split()

    print(words)
    sorted_words = sorted(words, key=len,reverse=True)
    print(sorted_words)
    sorted_string=""
    for i in sorted_words:
        sorted_string=sorted_string+i+" "

    print(sorted_string)

with open("output.txt", "w") as output_file:
        output_file.write(sorted_string)