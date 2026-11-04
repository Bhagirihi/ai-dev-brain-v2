// Inventory component per brain/DESIGN-SYSTEM.md: labeled input with error slot.
// Tokens only — no hardcoded colors/sizes.
import { Text, TextInput as RNTextInput, TextInputProps, View } from 'react-native';
import { colors, fontSize, radius, spacing } from '../lib/theme';

type Props = TextInputProps & {
  label: string;
  error?: string;
};

export function TextInput({ label, error, ...props }: Props) {
  return (
    <View>
      <Text style={{ color: colors.text, fontSize: fontSize.body, marginBottom: spacing.xs }}>
        {label}
      </Text>
      <RNTextInput
        style={{
          borderWidth: 1,
          borderColor: error ? colors.danger : colors.muted,
          borderRadius: radius.md,
          padding: spacing.md,
          fontSize: fontSize.body,
          color: colors.text,
          backgroundColor: colors.background,
        }}
        placeholderTextColor={colors.muted}
        {...props}
      />
      {error ? (
        <Text style={{ color: colors.danger, fontSize: fontSize.caption, marginTop: spacing.xs }}>
          {error}
        </Text>
      ) : null}
    </View>
  );
}
