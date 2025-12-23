import os
import numpy as np
from PIL import Image
import tensorflow as tf
from flask import Flask, request, render_template, jsonify
from tensorflow.keras.applications.efficientnet import preprocess_input
import io
import base64

app = Flask(__name__)
MODEL_PATH = 'trash_classifier.tflite'

try:
    interpreter = tf.lite.Interpreter(model_path=MODEL_PATH)
    interpreter.allocate_tensors()
    print("✅ Model loaded successfully!")
except Exception as e:
    print(f"❌ Error loading model: {e}")
    interpreter = None

if interpreter:
    input_details = interpreter.get_input_details()
    output_details = interpreter.get_output_details()
    INPUT_SHAPE = input_details[0]['shape'][1:3]
else:
    INPUT_SHAPE = (224, 224) # Default fallback

CLASS_NAMES = ['Hazardous', 'Non-Recyclable', 'Organic', 'Recyclable']

def preprocess_image_from_stream(image_stream):
    img = Image.open(image_stream).convert('RGB')
    img = img.resize(INPUT_SHAPE)
    img_array = np.array(img)
    img_array_expanded = np.expand_dims(img_array, axis=0)
    return img_array_expanded.astype(np.float32)

@app.route('/')
def index():
    # Just render the UI, no processing here
    return render_template('index.html')

@app.route('/predict', methods=['POST'])
def predict():
    if 'image' not in request.files:
        return jsonify({'error': "No image file provided."}), 400
    
    file = request.files['image']
    
    if file.filename == '':
        return jsonify({'error': "No image selected."}), 400

    if not interpreter:
        return jsonify({'error': "Model not loaded."}), 500

    try:
        # Read the image file into an in-memory bytes buffer
        image_bytes = file.read()
        
        # Preprocess
        processed_image = preprocess_image_from_stream(io.BytesIO(image_bytes))

        # Inference
        interpreter.set_tensor(input_details[0]['index'], processed_image)
        interpreter.invoke()
        output_data = interpreter.get_tensor(output_details[0]['index'])
        
        # Results
        predicted_class_index = np.argmax(output_data[0])
        prediction = CLASS_NAMES[predicted_class_index]
        confidence = float(np.max(output_data[0])) * 100
        
        # Encode image for display
        image_data = base64.b64encode(image_bytes).decode('utf-8')

        return jsonify({
            'prediction': prediction,
            'confidence': f"{confidence:.2f}",
            'image_data': image_data
        })

    except Exception as e:
        print(f"Error: {e}")
        return jsonify({'error': str(e)}), 500

if __name__ == '__main__':
    app.run(debug=True)