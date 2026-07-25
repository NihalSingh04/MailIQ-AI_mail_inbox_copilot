import "./Home.css";

function Home() {

    const connectGmail = () => {

        window.location.href =
            "http://localhost:8000/api/auth/login";

    };

    return (

        <div className="home">

            <div className="hero">

                <h1>MailIQ</h1>

                <p>
                    AI Inbox Intelligence Platform
                </p>

                <button
                    onClick={connectGmail}
                >
                    Connect Gmail
                </button>

            </div>

        </div>

    );

}

export default Home;