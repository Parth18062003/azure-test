import azure.functions as func
app=func.FunctionApp()
@app.event_grid_trigger(arg_name="event")
def capture_event(event:func.EventGridEvent):
 # Separate trigger exists to test Event Grid -> Eventarc conversion.
 print({"id":event.id,"type":event.event_type,"subject":event.subject,"data":event.get_json()})
