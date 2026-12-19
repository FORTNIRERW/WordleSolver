import time
start_timer = time.perf_counter()
words = []
better_words = []
cleaned_words = []
with open("words.text", "r") as f:
    for word in f.readlines():
        words.append(word)

    for word in words:
        better_words.append(word.replace("\n",""))
    for word in better_words:
        if len(word) != 5 or not word.isalpha():
            pass
        else:
            cleaned_words.append(word)
with open("cleaned_data.txt","a") as f:
    for i,word in enumerate(cleaned_words):
        f.write(word)
        f.write("\n")


end_time = time.perf_counter()
elapsed_time = end_time - start_timer
print(f"{elapsed_time:.4f}")

# mustcontain only letters
# must be 5 letters long