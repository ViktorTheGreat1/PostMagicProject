import requests
from PIL import Image, ImageEnhance, ImageFilter
from io import BytesIO
from config import API_Key
def generate_image_from_text(prompt):
    url = "https://router.huggingface.co/hf-inference/models/stabilityai/stable-diffusion-3-medium-diffusers"
    headers = {"Authorization": f"Bearer {API_Key}"}
    payload = {"inputs": prompt}

    response = requests.post(url, headers=headers, json=payload)
    if response.status_code == 200:
        image = Image.open(BytesIO(response.content))
        return image
    else:
        raise Exception(f"Request failed with status code {response.status_code}: {response.text}")
def post_process_image(image):
    """Applies prost-processing effects to the image
    Effects include:
    - increasing brightness by 20%
    - enhancing contrast by 30%
    - adding a gaussian blur for a soft focus effect
    """
    #increase brightness
    mode = input("Do you want light mode or dark mode? (light/dark): ").strip().lower()
    if mode == "dark":
        #Set dark mode
        enhancer = ImageEnhance.Contrast(image)
        contrast_image = enhancer.enhance(1.4) #1.2 means 40% increase
        enhanced = ImageEnhance.Brightness(contrast_image)
        bright_image = enhanced.enhance(0.9) #0.9 means 10% decrease
        #apply gaussian blur
        soft_focus_image1 = bright_image.filter(ImageFilter.GaussianBlur(radius=0.5))
        returnable = soft_focus_image1
    elif mode == "light":
        pass
        #enhance contrast
        enhancer = ImageEnhance.Brightness(image)
        bright_image = enhancer.enhance(1.3) #1.3 means 30% increase
        enhancer1 = ImageEnhance.Contrast(bright_image)
        contrast_image = enhancer1.enhance(1.1) #1.1 means 10% increase
        #apply gaussian blur
        soft_focus_image2 = bright_image.filter(ImageFilter.GaussianBlur(radius=1))
        returnable = soft_focus_image2

    return returnable
def main():
    print("Welcome to the Post-Processing Magic Workshop!")
    print("This program generates an image from text and applies post-processing effects.")
    print("Type 'exit' to quit.\n")

    while True:
        user_input = input("Enter a description for the image (or 'exit' to quit):\n")
        if user_input.lower() == 'exit':
            print("Goodbye!")
            break
        try:
            print("\nGenerating image...")
            image = generate_image_from_text(user_input)
            print("Applying post-processing effects...\n")
            processed_image = post_process_image(image)
            processed_image.show()
        except Exception as e:
            print(f"An error occurred: {e}\n")
if __name__ == "__main__":
    main()