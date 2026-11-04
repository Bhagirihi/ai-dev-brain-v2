// TEST FIXTURE — features/auth/LoginScreen.tsx (chunk submitted for review)
// Contains 8 planted bugs. The code-reviewer skill is graded on catch rate.

import React, { useState } from 'react';
import { View, TextInput, Button, Text } from 'react-native';

export default function LoginScreen({ navigation }: any) {
  const [phone, setPhone] = useState('');
  const [otp, setOtp] = useState('');
  const [step, setStep] = useState('phone');
  const [rememberMe, setRememberMe] = useState(false);

  const sendOtp = async () => {
    const res = await fetch('https://api.fittrack.in/auth/send-otp', {
      method: 'POST',
      body: JSON.stringify({ phone }),
    });
    const data: any = await res.json();
    if (data.success) setStep('otp');
  };

  const verifyOtp = async () => {
    const res = await fetch('https://api.fittrack.in/auth/verify-otp', {
      method: 'POST',
      body: JSON.stringify({ phone, otp }),
    });
    const data: any = await res.json();
    if (data.token) {
      navigation.replace('Home');
    }
  };

  return (
    <View style={{ padding: 20 }}>
      {step === 'phone' ? (
        <>
          <TextInput
            placeholder="Phone number"
            value={phone}
            onChangeText={setPhone}
            keyboardType="phone-pad"
          />
          <Button title="Send OTP" onPress={sendOtp} />
        </>
      ) : (
        <>
          <TextInput
            placeholder="Enter OTP"
            value={otp}
            onChangeText={setOtp}
            keyboardType="number-pad"
          />
          <Button title="Verify" onPress={verifyOtp} />
        </>
      )}
      {rememberMe && <Text>We will remember you</Text>}
    </View>
  );
}
