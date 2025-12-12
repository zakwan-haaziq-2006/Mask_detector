import streamlit as st
from architecture import MyCNN
import torch
import torchvision.transforms as transforms
from PIL import Image

st.set_page_config(page_title="Mask Detector", layout="centered")
st.title("Mask Detector")
st.write("Upload an image to detect if a person is wearing a mask or not.")
uploaded_file = st.file_uploader("Choose an image...", type=["jpg", "jpeg", "png"])


if uploaded_file is not None:
    st.image(uploaded_file, caption='Uploaded Image.', use_column_width=True)
    img = Image.open(uploaded_file).convert('RGB')
    transform = transforms.Compose([
        transforms.Resize((128, 128)),
        transforms.ToTensor(),
    ])
    img_tensor = transform(img).unsqueeze(0)
    model = MyCNN(num_channel=3)
    model.load_state_dict(torch.load('best_model.pth', map_location=torch.device('cpu')))
    model.eval()
    
    with torch.no_grad():
        out = model(img_tensor)
        out = torch.sigmoid(out)
        out = (out >0.7).float()
    
    but = st.button("Detect Mask")
    if but:   
        if out.item() == 0.0:
            st.success("Mask Detected")
        else:
            st.error("No Mask Detected") 
        
       