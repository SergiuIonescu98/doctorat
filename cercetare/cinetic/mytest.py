import sounddevice as sd

device_info = sd.query_devices(0)  # replace 0 with your input device index
print(device_info)



in_dev = sd.query_devices(12)
out_dev = sd.query_devices(12)

fs_in = int(in_dev['default_samplerate'])
fs_out = int(out_dev['default_samplerate'])

# Use the input device's samplerate
fs = fs_in  # usually works better for recording

print(fs_in)
print(fs_out)
