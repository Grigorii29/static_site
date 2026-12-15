from mimetypes import guess_type

file_path = r"C:\Users\Софья\Documents\PresentationEng24\презентация.pptx"
mime_type = guess_type(file_path)[0]
print(mime_type)  # application/vnd.openxmlformats-officedocument.presentationml.presentation