import { Routes, Route } from 'react-router-dom';
import Navbar from './components/Navbar';
import Footer from './components/Footer';
import Home from './pages/Home';
import About from './pages/About';
import QuickStart from './pages/QuickStart';
import APIDocs from './pages/APIDocs';
import Demo from './pages/Demo';
import './App.css';

function App() {
  return (
    <div className="app">
      <Navbar />
      <main className="app-content">
        <Routes>
          <Route path="/" element={<Home />} />
          <Route path="/about" element={<About />} />
          <Route path="/quickstart" element={<QuickStart />} />
          <Route path="/api" element={<APIDocs />} />
          <Route path="/demo" element={<Demo />} />
        </Routes>
      </main>
      <Footer />
    </div>
  );
}

export default App;
