import os
import tensorflow as tf
from tensorflow.keras.preprocessing.image import ImageDataGenerator
from tensorflow.keras.models import Sequential
from tensorflow.keras.layers import Conv2D, MaxPooling2D, Flatten, Dense, Dropout, BatchNormalization
from tensorflow.keras.callbacks import ModelCheckpoint

# Paths
data_dir = "data"
model_dir = "MODEL"
os.makedirs(model_dir, exist_ok=True)
model_save_path = os.path.join(model_dir, "sign_model.h5")
tflite_save_path = os.path.join(model_dir, "sign_model.tflite")
labels_path = os.path.join(model_dir, "labels.txt")

# Settings
img_size = 64
batch_size = 32
epochs = 25

# Prepare data
datagen = ImageDataGenerator(
    rescale=1./255,
    validation_split=0.2,
    rotation_range=15,
    width_shift_range=0.1,
    height_shift_range=0.1,
    zoom_range=0.2,
    shear_range=0.1,
    horizontal_flip=True
)

train_data = datagen.flow_from_directory(
    data_dir,
    target_size=(img_size, img_size),
    batch_size=batch_size,
    class_mode='categorical',
    subset='training'
)

val_data = datagen.flow_from_directory(
    data_dir,
    target_size=(img_size, img_size),
    batch_size=batch_size,
    class_mode='categorical',
    subset='validation'
)

# CNN Model
model = Sequential([
    Conv2D(32, (3, 3), activation='relu', input_shape=(img_size, img_size, 3)),
    BatchNormalization(),
    MaxPooling2D(),
    Dropout(0.2),

    Conv2D(64, (3, 3), activation='relu'),
    BatchNormalization(),
    MaxPooling2D(),
    Dropout(0.3),

    Conv2D(128, (3, 3), activation='relu'),
    BatchNormalization(),
    MaxPooling2D(),
    Dropout(0.4),

    Flatten(),
    Dense(256, activation='relu'),
    Dropout(0.5),
    Dense(train_data.num_classes, activation='softmax')
])

model.compile(optimizer='adam', loss='categorical_crossentropy', metrics=['accuracy'])

# Checkpoint to save best model
checkpoint = ModelCheckpoint(model_save_path, save_best_only=True, monitor='val_accuracy')

# Train
model.fit(train_data, validation_data=val_data, epochs=epochs, callbacks=[checkpoint])

# Save labels
labels = list(train_data.class_indices.keys())
with open(labels_path, "w") as f:
    for label in labels:
        f.write(f"{label}\n")

# Convert to TFLite
model = tf.keras.models.load_model(model_save_path)
converter = tf.lite.TFLiteConverter.from_keras_model(model)
tflite_model = converter.convert()

with open(tflite_save_path, "wb") as f:
    f.write(tflite_model)

print("✅ Training complete. Model saved in both .h5 and .tflite formats.")
