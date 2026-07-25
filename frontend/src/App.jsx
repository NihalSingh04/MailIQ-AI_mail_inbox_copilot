import { BrowserRouter, Routes, Route } from "react-router-dom";

import Landing from "./pages/Landing";
import Chat from "./pages/Chat";
import Callback from "./pages/Callback";

function App() {

    return (

        <BrowserRouter>

            <Routes>

                <Route
                    path="/"
                    element={<Landing />}
                />

                <Route
                    path="/chat"
                    element={<Chat />}
                />

                <Route
                    path="/callback"
                    element={<Callback />}
                />

            </Routes>

        </BrowserRouter>

    );
}

export default App;