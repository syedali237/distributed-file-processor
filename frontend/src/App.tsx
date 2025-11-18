import { useState } from 'react'
import './App.css'
import UploadForm from './components/UploadFile'

function App() {

  return (
    <>
      <h1 className="read-the-docs">
        Distributed file processing system
        <UploadForm />
      </h1>
    </>
  )
}

export default App
