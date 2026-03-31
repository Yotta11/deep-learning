import numpy as numpy
import matplotlib.pyplot as plt
import matplotlib .image as mpimg


import os
import zipfile

local_zip = '/PetImages.zip'

zip_ref = zipfile.ZipFile(local_zip, 'r')

zip_ref.extractall('/PetImages.zip')
zip_ref.close()