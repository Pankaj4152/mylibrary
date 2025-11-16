from Library.models.transformers.pipelines import summarize

# Example text to summarize. You can change this for your own tests.
text = "To illustrate an example of a long text to summarize, consider this paragraph: \"The vibrant Jodhpur, Rajasthan, is a city known for its stunning blue-painted houses, which give it the nickname 'The Blue City'. It's a bustling metropolis with a rich history, a fascinating blend of old and new, and a unique cultural identity. Jodhpur boasts impressive forts, like Mehrangarh Fort, and the historic Umaid Bhawan Palace, which is now a luxury hotel. The city is a hub for trade and commerce, and the local markets offer a wide variety of goods. Visitors can experience the warmth of Rajasthani hospitality and enjoy traditional cuisine. Jodhpur also offers access to the Thar Desert,  where one can experience the beauty of the desert landscape."

# Call the summarize function with the desired model.
# summary = summarize(text, model="t5", max_length=60, min_length=10)
# summary = summarize(text, model="bart", max_length=60, min_length=10)
summary = summarize(text, model="pegasus", max_length=60, min_length=10) 
print(summary)