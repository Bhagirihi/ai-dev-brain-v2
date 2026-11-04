// Phone input for the OTP login screen. Composes the inventory TextInput
// (reuse-ladder rung 1) — no new input chrome invented here.
import { useState } from 'react';
import { Text, View } from 'react-native';
import { colors, fontSize, spacing } from '../lib/theme';
import { formatPhoneDisplay, isValidIndianMobile, normalizePhone } from '../lib/phone';
import { TextInput } from './TextInput';

type Props = {
  value: string;
  onChange: (normalized: string, valid: boolean) => void;
};

export function PhoneInput({ value, onChange }: Props) {
  // Don't scream an error on the first keystroke: validate live, but only
  // surface the error after the first blur (touched).
  const [touched, setTouched] = useState(false);
  const valid = value === '' || isValidIndianMobile(value);
  const showError = touched && value !== '' && !valid;

  return (
    <View>
      <View style={{ flexDirection: 'row', alignItems: 'center' }}>
        <Text style={{ color: colors.muted, fontSize: fontSize.body, marginRight: spacing.xs }}>
          +91
        </Text>
        <View style={{ flex: 1 }}>
          <TextInput
            label="Mobile number"
            value={formatPhoneDisplay(value)}
            onChangeText={(text) => onChange(normalizePhone(text), isValidIndianMobile(text))}
            onBlur={() => setTouched(true)}
            keyboardType="phone-pad"
            maxLength={12} // 10 digits + 1 grouping space + headroom
            error={showError ? 'Enter a valid 10-digit mobile number' : undefined}
          />
        </View>
      </View>
    </View>
  );
}
