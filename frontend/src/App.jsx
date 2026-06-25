import { BrowserRouter as Router, Routes, Route } from 'react-router-dom';
import Login from './pages/Login';
import Dashboard from './pages/Dashboard';
import NewCase from './pages/NewCase';
import CaseDetail from './pages/CaseDetail';
import DocumentViewer from './pages/DocumentViewer';

function App() {
  return (
    <Router>
      <Routes>
        <Route path='/' element={<Login />} />
        <Route path='/dashboard' element={<Dashboard />} />
        <Route path='/new-case' element={<NewCase />} />
        <Route path='/case/:id' element={<CaseDetail />} />
        <Route path='/document/:id' element={<DocumentViewer />} />
      </Routes>
    </Router>
  );
}

export default App;
