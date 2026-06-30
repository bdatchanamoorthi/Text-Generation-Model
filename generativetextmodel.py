from transformers import pipeline
generator = pipeline(
    "text-generation",
    model="gpt2"
)

print("Model Loaded Successfully!")

def generate_text(prompt,
                  max_length=150,
                  temperature=0.8,
                  top_k=50,
                  top_p=0.95):

    result = generator(
        prompt,
        max_length=max_length,
        do_sample=True,
        temperature=temperature,
        top_k=top_k,
        top_p=top_p,
        num_return_sequences=1
    )

    return result[0]["generated_text"]
prompt = input("Enter a topic or prompt: ")

generated = generate_text(prompt)

print("\nGenerated Paragraph:\n")
print(generated)