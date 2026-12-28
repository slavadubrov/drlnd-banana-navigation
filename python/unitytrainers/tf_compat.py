"""Run the historical graph trainers with TensorFlow 2 and legacy Keras."""

import os

os.environ["TF_USE_LEGACY_KERAS"] = "1"

import tensorflow

tf = tensorflow.compat.v1

tf.disable_v2_behavior()
