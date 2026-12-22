# 1\. Look at the first 5 events 
print("--- First 5 lines of events.txt ---") 
with open("events.txt", "r") as f: 
    for _ in range(5): 
        print(f.readline().strip())
# 2\. Look at the first 5 image references 
print("\\n--- First 5 lines of images.txt ---") 
with open("images.txt", "r") as f: 
    for _ in range(5): print(f.readline().strip()) 
# 3\. Count total images
with open("images.txt", "r") as f:
     num_images = sum(1 for _ in f) 
     print(f"\\nTotal grayscale frames: {num_images}")