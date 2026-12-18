import React, { createContext, useContext, useEffect, useRef, useState } from 'react';
import { endpoints } from '@/api/endpoints';
import { tokenStorage, subscribeAuthChange } from '@/api/client';
import { queryClient } from '@/lib/queryClient';
import { User, UserPreferences } from '@/api/schemas';

interface AuthContextType {
  user: User | null;
  preferences: UserPreferences | null;
  isAuthenticated: boolean;
  isLoading: boolean;
  login: (email: string, password: string) => Promise<void>;
  register: (email: string, password: string, displayName: string) => Promise<void>;
  logout: () => Promise<void>;
  updateUserPreferences: (prefs: UserPreferences) => Promise<void>;
  refetchUser: () => Promise<void>;
}

const AuthContext = createContext<AuthContextType | undefined>(undefined);

export const AuthProvider: React.FC<{ children: React.ReactNode }> = ({ children }) => {
  const [user, setUser] = useState<User | null>(null);
  const [preferences, setPreferences] = useState<UserPreferences | null>(null);
  const [isLoading, setIsLoading] = useState(true);

  // Ignore stale profile responses after login, registration or logout.
  const sessionVersion = useRef(0);

  const fetchProfile = async () => {
    const version = sessionVersion.current;
    try {
      const data = await endpoints.getMe();
      if (version !== sessionVersion.current) return;
      setUser({
        id: data.id,
        email: data.email,
        display_name: data.display_name,
        created_at: data.created_at,
      });
      setPreferences(data.preferences || null);
    } catch {
      if (version !== sessionVersion.current) return;
      tokenStorage.clear();
      setUser(null);
      setPreferences(null);
    } finally {
      if (version === sessionVersion.current) setIsLoading(false);
    }
  };

  useEffect(() => {
    // Attempt initial session restore via httpOnly cookie or active in-memory token
    fetchProfile();

    const unsubscribe = subscribeAuthChange((isAuthed) => {
      if (!isAuthed) {
        setUser(null);
        setPreferences(null);
        queryClient.clear();
      }
    });

    return () => {
      unsubscribe();
    };
  }, []);

  const login = async (email: string, password: string) => {
    const version = ++sessionVersion.current;
    setIsLoading(false);
    const res = await endpoints.login({ email, password });
    if (version !== sessionVersion.current) return;
    tokenStorage.setAccessToken(res.access_token);
    setUser(res.user);
    // Fetch profile and preferences
    try {
      const profile = await endpoints.getMe();
      if (version === sessionVersion.current) setPreferences(profile.preferences || null);
    } catch {
      // ignore
    }
  };

  const register = async (email: string, password: string, displayName: string) => {
    const version = ++sessionVersion.current;
    setIsLoading(false);
    const res = await endpoints.register({ email, password, display_name: displayName });
    if (version !== sessionVersion.current) return;
    tokenStorage.setAccessToken(res.access_token);
    setUser(res.user);
  };

  const logout = async () => {
    ++sessionVersion.current;
    try {
      await endpoints.logout();
    } catch {
      // ignore
    } finally {
      tokenStorage.clear();
      setUser(null);
      setPreferences(null);
      setIsLoading(false);
      queryClient.clear();
    }
  };

  const updateUserPreferences = async (newPrefs: UserPreferences) => {
    const updated = await endpoints.updatePreferences(newPrefs);
    setPreferences(updated);
  };

  return (
    <AuthContext.Provider
      value={{
        user,
        preferences,
        isAuthenticated: !!user,
        isLoading,
        login,
        register,
        logout,
        updateUserPreferences,
        refetchUser: fetchProfile,
      }}
    >
      {children}
    </AuthContext.Provider>
  );
};

// eslint-disable-next-line react-refresh/only-export-components
export const useAuth = (): AuthContextType => {
  const context = useContext(AuthContext);
  if (!context) {
    throw new Error('useAuth must be used within an AuthProvider');
  }
  return context;
};

