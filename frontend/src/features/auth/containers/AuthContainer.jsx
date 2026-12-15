import { useState } from "react";
import { useDispatch, useSelector } from "react-redux";
import { loginUser, registerUser } from "../authSlice.js";
import LoginFormPresenter from "../components/LoginFormPresenter.jsx";

export default function AuthContainer({ open, initialMode = "login", onClose }) {
  const dispatch = useDispatch();
  const { status, error } = useSelector((state) => state.auth);
  const [mode, setMode] = useState(initialMode);
  const [name, setName] = useState("");
  const [email, setEmail] = useState("researcher@aitu.edu.kz");
  const [password, setPassword] = useState("astana2026");
  const [city, setCity] = useState("Astana");

  if (!open) {
    return null;
  }

  const submit = (event) => {
    event.preventDefault();
    const action = mode === "register"
      ? registerUser({ name, email, password, city })
      : loginUser({ email, password });
    dispatch(action).unwrap().then(onClose).catch(() => {});
  };

  const retry = () => {
    const action = mode === "register"
      ? registerUser({ name, email, password, city })
      : loginUser({ email, password });
    dispatch(action).unwrap().then(onClose).catch(() => {});
  };

  return (
    <LoginFormPresenter
      mode={mode}
      onModeChange={setMode}
      name={name}
      email={email}
      password={password}
      city={city}
      onNameChange={setName}
      onEmailChange={setEmail}
      onPasswordChange={setPassword}
      onCityChange={setCity}
      onSubmit={submit}
      onRetry={retry}
      onClose={onClose}
      status={status}
      error={error}
    />
  );
}
