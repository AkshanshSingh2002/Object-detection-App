import { useState } from "react";
import axios from 'axios';
import "./App.css";

function App() {
  const [images, setImages] = useState({});
  const [resultImages, setResultImages] = useState([]);


  const handleFileChange = (event) => {
    // console.log(event);
    // console.log("image upload handeler");    // Just for Debugging
    const files = event.target.files;
    if (files.length > 0) {
      // console.log(files);  // Debugging
      setImages(files); 
    }
  };

  const handleSubmit = async (event) => {
    event.preventDefault();
    // console.log(event);      // Debuggeing

    const formData = new FormData();
    // console.log(images);     // Debuggeing
    
    for (let i = 0; i < images.length; i++) {
      formData.append("files", images[i]);
    }

    try {
      const response = await axios.post(
        "http://localhost:8000/predict", 
        formData,
        {
          headers: { 'Content-Type': 'multipart/form-data' },
        });

        console.log(response.data);
        setResultImages(response.data.image_urls);        //image_urls <= resultImages <= results

      console.log(response);  // debugging
      console.log("response");
    } catch (error) {
      console.error("Error uploading files:", error);
    }
  };

  return (
    <div className="flex-grow box-shadow: shadow-2xl box-border border-1 p-4 ...">
      <h1 className="text-3xl font-bold underline dark:text-gray-700" >Object Detection Window</h1>

      <form onSubmit={handleSubmit}>
        <div className="flex">
          <input type="file" multiple onChange={handleFileChange} className="block w-half p-2 text-gray-900 border border-gray-300 rounded-lg bg-gray-50 text-l focus:ring-blue-500 focus:border-blue-500 dark:bg-gray-700 dark:border-gray-600 dark:placeholder-gray-400 dark:text-white dark:focus:ring-blue-500 dark:focus:border-blue-500 m-8"/>
          <button type="submit" className="shrink-0 z-10 inline-flex items-center py-2.5 px-2 text-sm font-medium text-center text-gray-900 bg-gray-100 border border-e-0 border-gray-300 dark:border-gray-700 dark:text-white rounded-s-lg hover:bg-gray-200 focus:ring-4 focus:outline-none focus:ring-gray-300 dark:bg-gray-600 dark:hover:bg-gray-700 dark:focus:ring-gray-800 h-10 m-8">Upload</button>
        </div>
      </form>

      {/* Display Detected Images*/}
      <div>
        <h2 className="text-3xl font-bold underline dark:text-gray-700">Detected Images</h2>
        {resultImages.length > 0 ? (
          resultImages.map((url, index) => (
            <img
              key={index}
              src={`http://localhost:8000${url}`}  
              alt={`Detected ${index}`}
              style={{ width: "300px", margin: "10px", border: "2px solid #000" }}
            />
          ))
        ) : (
          <p className="mt-2 text-m text-red-600 dark:text-red-500">NO Image Found</p>
        )}
      </div>
    </div>
  );
}

export default App;
