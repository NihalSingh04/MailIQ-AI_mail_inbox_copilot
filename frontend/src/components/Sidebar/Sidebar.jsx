import "./Sidebar.css";

import {
    FiMail,
    FiCalendar,
    FiCheckSquare,
    FiBriefcase,
    FiFileText,
    FiSettings,
} from "react-icons/fi";

import { PiStudentBold } from "react-icons/pi";

function Sidebar() {

    return (

        <aside className="sidebar">

            {/* ================= Logo ================= */}

            <div className="sidebar-logo">

                <div className="logo-circle">
                    <FiMail />
                </div>

                <div>

                    <h2>MailIQ</h2>

                    <p>AI Inbox Copilot</p>

                </div>

            </div>

            {/* ================= Status ================= */}

            <div className="sidebar-section">

                <h4>Status</h4>

                <div className="status-card">

                    <div>

                        <p>Gmail</p>

                        <span>Connected</span>

                    </div>

                    <div className="status-dot"></div>

                </div>

                <div className="status-card">

                    <div>

                        <p>Inbox</p>

                        <span>100 Emails Indexed</span>

                    </div>

                    <div className="status-dot"></div>

                </div>

            </div>

            {/* ================= Quick Prompts ================= */}

            <div className="sidebar-section">

                <h4>Quick Actions</h4>

                <button className="sidebar-btn active">

                    <FiFileText />

                    <span>Summarize Inbox</span>

                </button>

                <button className="sidebar-btn">

                    <FiCalendar />

                    <span>Meetings</span>

                </button>

                <button className="sidebar-btn">

                    <FiCheckSquare />

                    <span>Tasks</span>

                </button>

                <button className="sidebar-btn">

                    <FiBriefcase />

                    <span>Jobs</span>

                </button>

                <button className="sidebar-btn">

                    <PiStudentBold />

                    <span>Internships</span>

                </button>

            </div>

            {/* ================= Footer ================= */}

            <div className="sidebar-footer">

                <button className="sidebar-btn">

                    <FiSettings />

                    <span>Settings</span>

                </button>

                <div className="profile-card">

                    <div className="avatar">
                        N
                    </div>

                    <div>

                        <h5>Nihal Singh</h5>

                        <p>Connected Session</p>

                    </div>

                </div>

            </div>

        </aside>

    );

}

export default Sidebar;