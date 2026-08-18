# better to print the file name which being processing 

import whisper  # external module 

import os 

import json
# now using whisper we have to convert our audio file into the text


# step-01 load the whisper model 
model=whisper.load_model("base")

# step-02 get all audio file one by one and perform translate operation using whisper
audio_files=os.listdir("audio")
for audio_file in audio_files:
 
  print("processing the:",audio_file)
  text_result=model.transcribe(
    f"audio/{audio_file}",
    task="translate",
    language="hi"
  )
  print(text_result)  # dicstinalry 
  print(type(text_result)) # dictinalry 
  # extract usefull information 
  segements=[]
  lecture_title=audio_file.split("_")[1].split(".")[0]
  for chunk  in text_result["segments"]:
    segements.append({"id":chunk["id"],"lecture_title":lecture_title,"start":chunk["start"],"end":chunk["end"],"text":chunk["text"]})



  json_format=json.dumps({"text":text_result["text"],"segements":segements}, indent=4) # it will convert the python data type in to the json 
  print(type(json_format))


  # now bcz we have a json data now we can save it in a file 
  file_name=audio_file.split(".")[0]
  file=open(f"json/{file_name}.json","w") #open the file in write mode 
  file.write(json_format) # we have wrote here 
  file.close()  # closed the file



  


