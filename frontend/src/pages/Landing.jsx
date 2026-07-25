import { useNavigate } from "react-router-dom";
import "./Landing.css";

function Landing() {

    const navigate = useNavigate();
    return (
        <div className="landing-page">

            <section className="hero">

                <div className="hero-content">

                    <p className="badge">
                        AI Powered Gmail Assistant
                    </p>

                    <h1>
                        Chat with your Gmail
                    </h1>

                    <p className="description">
                        Connect your Gmail account, index your emails,
                        and ask natural language questions using AI.
                    </p>

                    <button className="connect-btn"
                    onClick={() => navigate("/chat")}>
                        Connect Gmail
                    </button>

                </div>

            </section>

        </div>
    );
}

export default Landing;