import { useEffect, useState } from "react";
import { useDispatch, useSelector } from "react-redux";
import AuthContainer from "../features/auth/containers/AuthContainer.jsx";
import ProfileSidebarItemPresenter from "../features/auth/components/ProfileSidebarItemPresenter.jsx";
import { fetchCurrentUser, logoutUser } from "../features/auth/authSlice.js";
import NbsMapCatalogContainer from "../features/nbsCatalog/containers/NbsMapCatalogContainer.jsx";
import AnalyticsDrawerContainer from "../features/analyticsForecast/containers/AnalyticsDrawerContainer.jsx";
import RiskAlertsContainer from "../features/riskAlerts/containers/RiskAlertsContainer.jsx";

export default function App() {
  const dispatch = useDispatch();
  const { user, token } = useSelector((state) => state.auth);
  const [authModalOpen, setAuthModalOpen] = useState(false);
  const [authMode, setAuthMode] = useState("login");

  useEffect(() => {
    if (token) {
      dispatch(fetchCurrentUser());
    }
  }, [dispatch, token]);

  const openAuth = (mode = "login") => {
    setAuthMode(mode);
    setAuthModalOpen(true);
  };

  return (
    <div className="relative h-screen w-screen overflow-hidden bg-slate-200">
      <NbsMapCatalogContainer
        profileSlot={
          <ProfileSidebarItemPresenter
            user={user}
            onLogout={() => dispatch(logoutUser())}
            onOpenAuth={openAuth}
          />
        }
        alertsSlot={<RiskAlertsContainer />}
      />

      <AnalyticsDrawerContainer />
      <AuthContainer
        key={authMode}
        open={authModalOpen}
        initialMode={authMode}
        onClose={() => setAuthModalOpen(false)}
      />
    </div>
  );
}
